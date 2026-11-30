# 馆阁楷 GuanGe Kai 对外契约（CONTRACTS）

> 文档ID：`GGT-API-001`｜状态：生效 v1.0｜归属：主会话｜生效：`2026-11-30`
> 关联：[project.md](project.md)「接口」、[HANDOVER](HANDOVER.md)、[治理规范](../yiAgent/docs/11-上下游接口.md)
> 一句话：本文件是跨仓协作合同；代码与本文冲突时先停下对齐，不得单方面按代码执行。

## 1. 读谁（本仓的输入）

| 上游 | 提供方 | 入口 | 格式与版本 | 频率/时机 | 失败怎么办 |
|---|---|---|---|---|---|
| 写本扫描 PDF | 所有者提供 | 仓库根三份 PDF（不入库） | PDF，公版扫描件 | 构建前 | 缺失则中止，不用替代扫描件 |
| 基础楷体 | LXGW WenKai | `data/base/LXGWWenKai-Regular.ttf`（不入库） | TTF / OFL 1.1 | 切字配对前 | 缺失则中止 |
| 模型候选 | DSH_Model_Pipeline | `DSH_Model_Pipeline/projects/m2-gan-b/provenance/` | JSONL 轮廓 + dataset envelope | 发版前 | 未冻结则拒绝打包 |
| 训练检查点 | 本仓或 Model 侧 | `work*/ckpt/*.pt` | PyTorch checkpoint | 生成前 | 缺失/哈希不符则中止 |

**只读声明**：对上游路径只读；需要上游变更时发跨仓工单，不自行改上游。

## 2. 谁读我（本仓的输出）

| 消费方 | 消费内容 | 入口 | 格式 | 兼容承诺 | 通知方式 |
|---|---|---|---|---|---|
| 用户 | 字体安装包 | `release*/*.ttf`、`GuanGeKai-*.zip` | TTF/glyf，UPM 1000 | 见第 5 节 | 发布说明 |
| DSH_Font_Pipeline | 字体门禁/结构检查 | `build/*.ttf`、`release*/provenance.json` | TTF + JSON | 见第 5 节 | 发版前工单 |
| 审计/治理 | 计数与工作点 | `data/release-{a,b,c}.json` | JSON | 字段只增不删 | 发版说明 |

**产物清单**

| 产物 | 路径 | 生成命令 | 可重建 | 入 git |
|---|---|---|---|---|
| A 线字体 | `build/GuanGeKai-Regular.ttf`、`build/GuanGeKai-Real.ttf` | `07_build_real.py` → `11_build_full.py` → `13_extend_punct.py` | 是 | 否 |
| B 线字体 | `build/GuanGeKai-B-*.ttf` | `57_build_real_b.py` → `62_build_full_b.py` → `13_extend_punct.py --line B` | 是 | 否 |
| C 线字体 | `build/GuanGeKai-C-*.ttf` | `76_build_real_c.py` → `79_build_full_c.py` → `13_extend_punct.py --line C` | 是 | 否 |
| 发布包 | `release*/`、`GuanGeKai-*.zip` | `14/64/81_package*.py` + zip | 是（字节可复现以发布记录为准） | 否 |
| 逐字来源 | `release*/provenance.json` | 打包脚本 | 是 | 否（随包分发） |
| 发布计数 | `data/release-{a,b,c}.json` | 发版维护人 | 是 | 是 |

## 3. 不变量

| ID | 不变量 | 违反后果 | 验证方式 |
|---|---|---|---|
| INV-1 | `cmap` = 20,992 基本区 + 42 标点/数字/空格 = **21,034** | 下游覆盖率检查失败 | `13_qa.py`、`63_qa_b.py`、`80_qa_c.py`、`punct_set.verify` |
| INV-2 | `-Real.ttf` 不含标点，且每字来自真迹 | 来源承诺失效 | `13_qa.py` real-subset 行、`provenance.json` |
| INV-3 | 家族名不含 LXGW 保留字体名；name 表 ID 13/14 写 OFL 1.1 | 许可合规风险 | `83_verify_ab_c.py`、97 术语检查 |
| INV-4 | 每线版本唯一源为 `VERSION*`；发布说明版本与字体 name 表一致 | 版本漂移 | `audit_projects.py`、`check_drift.py` |
| INV-5 | 已发布 zip 与 `SHA256SUMS` 逐字节一致 | 用户校验失败 | `shasum -a 256 -c SHA256SUMS`、`83_verify_ab_c.py` |
| INV-6 | 三线字集口径只由 `scripts/punct_set.py` 定义 | 文档/脚本各写一套数字 | `punct_set.verify()`、97 术语检查 |

## 4. 格式版本

| 项 | 值 | 说明 |
|---|---|---|
| 字体格式 | TTF/glyf，UPM 1000 | 不提供 OTF/CFF 变体 |
| 编码 | UTF-8（文档/JSON） | 禁止 BOM |
| 时区 | Asia/Shanghai | 发布日期按本地日 |
| 坐标系 | 无（字体单位） | 字面框 0–880，ASC 880 / DESC −120 |
| provenance | JSON，键为字符、值为来源枚举 | A：`real/gan_ep90/gan_ep80/ribbon_fb/punct`；B：`real/gan/gan_ht/ribbon_fb/punct`；C：`real/gan/ribbon_fb/punct` |
| release JSON | 单文件，按线 | 字段只增不删；新增字段在 CHANGELOG 记 |

**版本规则**：字体版本与格式版本解耦；不兼容变更（字集口径、家族名、许可证）必须升主版本并提前通知下游。

## 5. 兼容承诺

- **向后兼容**：新增码位、修正单个字形、补充 provenance 字段 → 允许，发 patch 版本并说明。
- **不兼容**：删除/改名/改字集口径/改家族名/改许可证 → 升主版本 + 发跨仓工单 + 通知。
- **禁止**：静默修改已发布哈希、重写历史发布包、未签收就改下游依赖的字段。
- 已发布制品不改写：发现错误用 ERRATA 登记，新版本另起。

## 6. 失败模式

| 失败场景 | 检测方式 | 对外表现 | 降级/补偿 | 负责方 |
|---|---|---|---|---|
| 源 PDF/基础字体缺失 | 脚本前置检查 | 非零退出，不产出字体 | 中止并报缺失路径 | 本仓 |
| 检查点/数据哈希不符 | `31_ckpt_manifest.py`、`build_manifest.json` | 中止生成/打包 | 恢复快照或重训 | 本仓 |
| 覆盖率不足/空字形 | `13_qa.py` 硬闸 | 中止，不打包 | 修复后重跑 | 本仓 |
| 发布包内文件哈希不符 | `SHA256SUMS` 自检、`83_verify_ab_c.py` | 拒绝发布 | 重新打包 | 本仓/所有者 |
| 下游门禁不通过 | Font Pipeline | 不签发布 | 回退或另起候选 | 下游/所有者 |

### 6.1 超时、重试与幂等

| 项 | 值 | 说明 |
|---|---|---|
| 超时阈值 | 不适用 | 本仓为离线构建，无网络接口 |
| 重试策略 | 不适用 | 构建失败按日志修复后重跑 |
| 幂等键 | 字体 SHA-256 | 同一输入可重建同一字节（时间戳已钉死） |
| 断点续跑 | 部分脚本支持 `--resume`/缓存 | 生成与打包以产物哈希校验为准 |

## 7. 样例

**输出样例（`data/release-a.json` 摘要）**

```json
{
  "version": "1.7.3",
  "counts": {"real": 2261, "gan_ep90": 17248, "gan_ep80": 706, "ribbon_fb": 777, "punct": 42},
  "artifacts": {"regular_sha256": "89120d52209446a3...", "real_sha256": "59b1154d5e0d6b2d..."}
}
```

**最小消费示例**

```bash
python3 scripts/13_qa.py --font build/GuanGeKai-Regular.ttf
shasum -a 256 -c release/SHA256SUMS
```

## 8. 变更记录

| 版本 | 日期 | 变更 | 类型 | 工单/REQ | 消费方签收 |
|---|---|---|---|---|---|
| v1.0 | 2026-11-30 | 建立三线字体交付契约与不变量 | 兼容 | W1 派发单 | 待签收 |
