# M2 训练 + 字体评价 v3（对两份设计稿的升级稿）

> 来源：`DSH_Model_Pipeline/docs/M2-TRAINING-PLAN.md`、`docs/FONT-EVAL-METRICS.md`。
> 定位：**设计稿升级，不启动训练**。核心否决项保留：**不做六维加权总分，结构必须是第一层硬闸**。
> 与原稿的区别：补了“可执行契约”（冻结集、样本量、阈值预注册、test 锁定、seed/CI、人评协议），
> 把 D1/D2 从“看 20 个字”升级为“能做决策的最小实验”。

## 0. 结论不变，但把边界钉死

- 90 轮不提升：**停训，不做 90→150**。
- 优先级：**数据/结构目标 > 架构替换 > 训练轮数**。
- 风格指标只能筛查；**结构 + Font 工程是硬闸**；硬闸失败时，任何风格分都不能救。
- 不设“总分”“加权分”“综合评分”。每一层独立判定，最终 gate 是布尔组合。

## 1. 先冻结评估契约（D0，先于任何训练）

在 D1 之前先落 `EVAL-CONTRACT-v1.md`，内容必须包括：

1. **数据集与用途**
   - `train`：只训练；
   - `val`：≥200 字，按字分组（group-by-glyph），用于 checkpoint/工作点选择；**不能是 val 41/101 这种小集**；
   - `clean629`：单次字外部泛化集，**只做最终 test，不参与选择**；
   - `test`：冻结、锁定、hash 化；test 只评一次；
   - 所有 split 的 `group-by-glyph` + leakage=0；同一字不能跨 train/val/test。
2. **指标定义与版本**
   - 每个指标写公式、输入分辨率、预处理、对齐方式、bootstrap 次数、报告字段；
   - 所有原始 per-glyph 值落盘；报告不得只给 2 位小数；
   - 指标实现 hash 与评测集 hash 写入 gate report。
3. **阈值预注册**
   - 先测 B ep80/现有基线，再定阈值；定完冻结；
   - 硬闸阈值不允许在 test 上调整；
   - 阈值=观测值时必须标 `zero_margin` 并披露。
4. **test 访问控制**
   - `TEST-LOCK.md` + 访问日志；只有在 candidate 冻结后才允许跑 test；
   - 任何 test 反馈不得用于改 checkpoint/阈值/工作点。

## 2. D1 诊断：20 字升级为 100 字分层诊断

20 字只能“看感觉”，不能支撑决策。D1 改为 **100 字、分层、盲评、不训练**：

| 层 | 样本 | 目的 |
|---|---|---|
| 训练多实例字 | 30 | 是否记住训练分布 |
| 单次字/clean629 | 30 | 泛化 |
| 高频常用字 | 20 | 用户最常看到 |
| 复杂/易混字 | 20 | 结构瓶颈 |
| 标签低置信/单 OCR | 10 | 标签污染 |

每字四格：训练真迹、训练输出、clean 真迹、clean 输出；只判：
`结构对/错`（缺笔、粘连、碎片、孔洞、笔画数/方向）、`笔形差`、`标签可疑`。
输出：每层 failure rate + 95% CI，而不是一句“看起来还行”。

决策矩阵：

| D1 结果 | 结论 | 下一步 |
|---|---|---|
| train 好、clean 差 | 泛化/数据多样性 | 多实例、数据扩充 |
| 两类都差 | 目标/容量/表示 | 结构损失、512、架构 |
| 结构对、笔形差 | style/损失 | 风格损失/ink 校准 |
| 结构错、粘连/缺笔 | 结构约束 | skeleton/topology loss |
| 标签可疑多 | 标签问题 | 先清标签，不训练 |

## 3. D2 单变量实验：先有评测器，再做实验

**顺序硬性要求：evaluator v2 先落地，D2 才能开始。** 当前 median 口径不足以选模。

### 3.1 实验契约

- 只改一个变量；最多 20–30 epoch；
- 只用 val 选择；不碰 test；
- 每个实验记录：数据 hash、脚本 hash、超参、随机种子、完整 per-glyph 结果；
- 至少 2 个 seed（或 2 次独立训练）才可作为候选；
- 预注册主终点：**结构 `char_ok` failure rate** + **chamfer mean/p90/CI** + **ink median/CI**；不允许事后换终点。

### 3.2 实验优先级

| 顺序 | 变量 | 判定 |
|---|---|---|
| D2-0 | baseline（当前配方） | 对照，固定 seed |
| D2-1 | lr decay / EMA | 排除“震荡不是收敛” |
| D2-2 | multi-instance K=2/4 | 数据多样性是否改善泛化 |
| D2-3 | structure loss（端点/交叉/连通/孔洞） | 结构错误是否下降 |
| D2-4 | ink calibration | ink 中位/CI 是否回到 band，且不伤结构 |
| D2-5 | 512 | 细节/结构是否只在 256 下丢失 |
| D2-6 | 架构（最后） | 前面都证明不够才做 |

任何一步 val 不改善 → 停止该方向，不进入下一步。

## 4. 数据方案（比模型更优先）

1. **多实例对**：每字 K=2/4 个真实实例，不只取 medoid；同字全部实例在同一 split；val/clean/test 完全排除。
2. **A/B/C 分开**：A 不再扩源（所有者已定）；B/C 扩源必须先做授权/公版审查；不得跨线混合训练/评价。
3. **数据质量**：OCR 错配、裁片残缺、污损、合并格先清；异体字按抄本实际写法保留。
4. **split 产物**：`split.json` 记录每个字的 file/page/col/row、来源、是否训练；hash 化。
5. **标签**：没有字级真值的线（C）先做标签审计；标签错误率未测前，不进入训练对比。

## 5. 结构目标：写本不是刻本，判据必须对源 mask

- 结构硬闸用：端点/交叉点/分支/连通域/孔洞数、笔画数/方向、粘连/缺笔/碎片；
- **不得用文楷拓扑当结构判据**（E28 已证循环论证）；
- 有源裁片：对源 mask；无源裁片（合成）：对目标真迹样本 + 人工复核；
- 手写开口/连笔是风格，不是缺陷：必须用 source mask 两栏区分；
- 结构 gate 的输出是**逐字 `char_ok`**，不是字体平均分。

## 6. 评价 v3：四层独立，不设总分

### Layer 1 结构硬闸（先于风格）

逐字判：

- skeleton topology：端点/交叉/分支/连通域/孔洞 vs 参照（源 mask 优先）；
- 粘连、缺笔、碎片、黑块；
- 笔画数/方向是否系统性缺失；
- 32px 渲染 OCR 字符准确率（辅助，不作唯一证据）；
- `char_ok` 逐字布尔。

**release 规则**：已知坏字必须 quarantine/回退；抽样结构失败率 95% CI 上界必须 ≤ 预注册阈值（建议 ≤1%，owner 确认）；否则 fail。结构不允许用风格分补偿。

### Layer 2 风格监测（不能只 median）

每个指标都报 median / mean / p90 / bootstrap 95% CI / 尾部 fraction：

| 指标 | 必须报告 |
|---|---|
| chamfer | median、mean、p90、CI、`>6px fraction` |
| ink | median、mean、p90、CI；按横/竖/撇/捺分方向 |
| width / capKS / stroke_std | 分布 KS、端帽 KS、笔内 std |
| style distribution | 生成集 vs 真迹的 KS/MMD，不只逐字平均 |

当前 M2 30 的具体问题必须写进 gate：median 5.779 但 **mean 6.228、p90 9.032、284/629 >6px（45%）**；ink 1.111、capKS .058（B ep80 .028）。这种分布**不能因 median 好看而 pass**。

**风格 gate 规则**：
- median 和 mean 各自有阈值；`mean CI`、`p90`、`>6px fraction` 作为独立项；
- ink 的 median/CI 必须同时在预注册 band；
- 任何一项超阈即 fail；不允许“别的项好就拉平”；
- 压线（阈值附近）必须标 `borderline`，不得显示普通 pass。

### Layer 3 Font 工程硬闸（在最终 TTF 上）

- cmap/coverage：0 missing / 0 empty；
- bbox/重心/字面框分布；
- 12/16/24/32px 渲染：粘连、断笔、缺笔、黑块；
- 轮廓自交、极小碎片、节点爆炸；
- 跨字号/跨字集墨量 σ；
- 真实段落排版样张（不是孤立方块图）。

任何一项硬失败 → fail；不能用风格分补偿。

### Layer 4 人评

- 真迹/生成/文楷三选一或 2AFC/排序；
- 200–300 字，按字频加权；高频字权重更高；
- 盲评、非项目参与者、记录 inter-rater；
- 报告偏好率 + 95% CI；低频层单独报，不平均掉；
- 人评不过，不 release。

### Gate 组合

```
结构硬闸 PASS
AND Font 工程硬闸 PASS
AND 风格每项独立阈值 PASS
AND 人评 PASS
AND 2 seed/CI 稳定
AND test 只评一次且未回改
=> release candidate
```

任一项 fail = fail；压线 = `borderline`；未测 = `not evaluated`，不得写成 pass。**不设加权总分。**

## 7. 停止条件（可判定）

- val 主终点连续 5–10 epoch 无实质提升（预注册最小改善量）；
- 多实例/结构损失都不改善 val；
- train 好、clean 差且差异来自数据多样性（先补数据，不加深）；
- 只有 test 变好、val 不动（禁止，视为选择偏差）；
- 任何 test 反馈被用于改 checkpoint/阈值（实验作废）。

## 8. 立即下一步（按顺序）

1. 写 `EVAL-CONTRACT-v1.md`：split、指标公式、阈值预注册、test lock；
2. 实现 evaluator v2：per-glyph 原值 + skeleton topology + TTF 渲染 + 人评模板；
3. 用现有 B ep80/clean629 跑一次基线报告，确认能复现 B ep80 .531/1.069/5.62/2.7%；
4. 做 D1 100 字分层诊断（不训练）；
5. 做 D1b 数据审计（多实例、标签、split leakage）；
6. 才启动 D2-1/D2-2（单变量、val 选择、不碰 test）；
7. 评估器/阈值未冻结前：不 generate 30/40/80，不发版。

## 9. 明确不做

- 不做六维/多维加权总分；
- 不把结构错误藏在风格均分里；
- 不在 test 上选 checkpoint/阈值/工作点；
- 不用 2 位小数做 pass/fail；
- 不用 `broken=dice<0.30` 代替真实结构崩坏；
- 不用 generated-only 代替 full B；
- 不把 canonical B 当 M2 训练结果；
- 不在 90 轮基础上无脑加 150/200。
