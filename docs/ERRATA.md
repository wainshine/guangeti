# 勘误（三线共用）

> 记录**已发布制品与历史文档中不再更正的错误**，避免每个接手的人都重新考古一次。
> 规范见 `docs/GLOSSARY.md`；迁移计划见 `docs/CONVENTIONS.md`。

## E1.《四书白文》是写本，不是刻本（2026-10-28）

**结论**：《四书白文》十八卷是**明代精写本**（手书墨迹），不是刻本。旧文档里 60 余处「刻本」均为错误。

**一手证据**（本地 PDF 第 11 页，600 dpi，见 `docs/images/manuscript-evidence.jpg`）：

1. **版心空白**：中缝无书名、卷次、叶码、刻工、牌记——刻本正常都会刻这些；
2. 笔画有墨色浓淡、末端锋芒、牵丝飞白；同一页字径不匀、基线起伏；
3. 朱色句读与墨字分属不同颜色层、位置不贴合字形（后加圈点）。

旁证：书格将该书归入「稿钞本」，著录为「明代精写本」，原站文件名含「明钞本」。

**影响范围**：

| 位置 | 状态 |
|---|---|
| 仓库文档 | 由 `docs/GLOSSARY.md` §4 规范，`scripts/97_check_terms.py` 检查 |
| 历史发布说明（`docs/RELEASE-*`） | **保留原文**，不逐一更正 |
| 历史审计（`docs/AUDIT-*`） | **保留原文** |
| 研究记录（`docs/EXPERIMENTS.md`、`method.md`） | 只改结论句里承重的表述，其余保留 |
| 已发布字体元数据 | 见 E2 |

**指标不受影响**：Dice、墨量、chamfer、孔洞、端帽都是对图像测的，与「刻/写」无关，**无需重算**。

## E2. 已发布字体的 name 表曾写 woodblock（**v1.7.0 已修复**）

`build/GuanGeKai-Regular.ttf` 的 name ID 0 为
`Real glyphs extracted from the Ming woodblock print 四書白文...`。

- 源字符串已在 `scripts/11_build_full.py:51` 改为 manuscript，**v1.7.0 重建后已生效**（`6dfd79d6…`）；
- v1.6.5 二进制**不重建**（重建会改 TTF 哈希、连带 `release/SHA256SUMS` 与 `83_verify_ab_c.py` 的基线）；
- `97_check_terms.py` 对 `build/*.ttf` 加白名单，输出里单列「已知遗留」。

## E3. 包内 README 停留在发布时措辞（历史快照；当前包已对齐）

**事实（2026-11-30 复核）**：`release/`、`release-b/`、`release-c/` 在 2026-11-15 重打包，
包内 `README.md` 已分别是 **A v1.7.3 / B v1.2.5 / C v1.4.0**（`release/README.md` 头部、
`release-b/README.md:17`、`release-c/README.md:18`），不再是旧快照。

**历史**：更早的包（`release/README.md` v1.6.5、`release-b/README.md` v1.2.1、
`release-c/README.md` v1.0.1）是发布时快照，按“不重新发版”原则未改；C v1.0.1 在 2026-10-28
三线联合发版时重打包，drift 已解除。

**决定**：已发布包不重打包改写；`83_verify_ab_c.py` 的 zip 哈希视为发布快照，不随文档变动。
包内 README 是根 README 的副本，**相对链接在包内可能失效**（例如指向 `docs/` 的链接）；
下一版 `14_package.py` 应剥离/改写相对链接，或在包内 README 顶部注明“本包只含字体与许可，
文档链接请回仓库查看”（P1-13，代码批）。

## E4. `release*/specimen.png` 与 `book-vs-font*.png` 带旧措辞

这些图里印着「明代《四書白文》刻本」，且都在 `release*/SHA256SUMS` 内。

- 仓库里的 `docs/images/specimen.png` 可重出（生成器 `scripts/12_specimen.py` 已改）；
- 包内旧图**不动**（`release/book-vs-font.png` 2026-10-26、`release-b/book-vs-font-b.jpg` 2026-10-27、
  `release-c/book-vs-font-c.jpg` 2026-10-29；C 图注本就写「重寫本」，不在本条）；
- 若要整包更新，需一次正式发版（改哈希、改 `83`、改 DATA），不在本轮范围。

## E5. A 线红像素比例（旧数字更正过一次，这次改成分布）

旧 `AGENTS.md` 写「每页红像素 0.08–0.16%」。全库 410 页实测（100 dpi，`pageproc.red_mask`）：

```
p5 0.086% | 中位 0.265% | p95 19.97% | 最大 97.99%
<0.18% 的页 123 张；>0.27% 的页 201 张；>5% 的页 22 张（红封面/红印/暖色纸）
正文页抽样 8 页：0.098–0.271%
```

**不要当常数用**：多数正文页在 0.1–0.4%，但有整页发红的例外。
结论不变——`red_mask()` 一直在跑，四书这份红色标记少、收益接近 0。

## E6. 《永乐大典》C 线真迹集含碎片格（已记录，未修）

`work-c/chosen.jsonl` 中约 0.1% 的样本 `ink<0.05`（碎片），例：`覽` 的 chosen 样本
`p14_0061_c00_l10_s012.png` 是页边碎片（`ink 0.025`，`agree_ab=True` 但内容是碎片）。
成因：页边切格产生碎片 → 标签按行序列分配 → 双见证只验行文本。修复方案见
`docs/CONVENTIONS.md` 之外的 C 线专项（结构闸 + 格级对账），由 C 线会话执行。

## E7. `work/generated_simplified.jsonl` 的清理记录不成立

**记录**：`docs/DATA.md` §7 曾写「`work/generated_simplified.jsonl` 已删除，与 `work/generated.jsonl`
内容完全相同（sha256 一致）」。

**实测（2026-10-30）**：

```
文件存在                        187 MB
sha256(generated.jsonl)         8360364bb7704c41…
sha256(generated_simplified)    9511eed31da56d31…
```

两条都不成立：文件没删，内容也不同。全仓库没有脚本引用它，`docs/` 里只有这一行记录。

**处置**：文件暂留（来源与用途待查，删除不可逆）；`docs/DATA.md` 的该行已改为「保留（待查）」。

**教训**：清理记录必须附一条可复跑的命令（`ls` + `sha256sum`），否则等于没记。

## E8. 已发布包内 `OFL.txt` 的来源描述曾写 woodblock print（旧包接受 drift，当前文件已修）

**范围**：`OFL.txt` 第 8 行 "Real (scanned) glyphs ... vectorised from the Ming-dynasty woodblock print"。

**现状（2026-11-30 复核）**：

- 仓库根 `OFL.txt`、`release/OFL.txt`、`release-b/OFL.txt`、`release-c/OFL.txt` 均已改为
  **`Ming-dynasty manuscript`**；当前三个发布包 `GuanGeKai-v1.7.3.zip` / `GuanGeKai-B-v1.2.5.zip` /
  `GuanGeKai-C-v1.4.0.zip` 内 `OFL.txt` 也是 `manuscript`（实测 `unzip -p`）。
- **历史包** `GuanGeKai-v1.7.2.zip` / `GuanGeKai-B-v1.2.4.zip` / `GuanGeKai-C-v1.3.0.zip` 内仍是
  `woodblock print`，属发布时快照；按所有者 2026-11-14 裁决**不为此单独 patch 重发**，
  不改包内文件（否则 `SHA256SUMS` 与 zip 哈希变化，成本大于收益）。

**性质**：仅**来源描述**偏差；OFL 1.1 许可正文、许可 URL、版权行完整，不涉及许可条款、不影响授权与分发。

**将来**：若因其他原因重新打包历史包，必须顺带把该句改为 `Ming manuscript`；
新增许可来源检查只对**新构建**生效，不做追溯阻断。

## E9. 「真迹地板 5.16 / GAN 5.92 / 差 15%」口径不成立（已撤回）

**原表述**（AGENTS、README、PROJECT_STATE、EXPERIMENTS E32）：
“真迹互比地板 5.16 px，GAN 5.92 px，仍差 15%（0.77 px，KS p<0.001）”。

**复现（2026-11-14，`scripts/43_chamfer_floor.py` + `work/chamfer_floor.json`）**：

| 口径 | 中位 | n |
|---|---|---|
| 同字两样本（floor，`work/pairs_multi.npz`） | **5.42**（CI 5.28–5.60） | 800 对 |
| clean617（单次字，未见）GAN | **6.13** | 617 |

两个旧数字都没复现；更关键的是**字集不同**：地板用重复字、GAN 数字用单次字。
重复字更常见规整、单次字更生僻，直接相除会把字集难度算成模型差距。

**处置**：AGENTS / README / PROJECT_STATE / EXPERIMENTS E32 全部改为
“地板 5.42（n=800，重复字）；clean617 GAN 6.13（n=617）；不直接相除”。
**禁止再引用“5.92 / 5.16 / 差 15%”**。

## E10. v1.7.1 实发 21,036（44 码位），与 v1.7.1 说明的“20,992 → 21,034 + 44”矛盾（历史口径）

**事实**：v1.7.1 发布包实际 `cmap` 为 **21,036**（20,992 基本区 + 44 个新增码位，含 `U+201C/U+201D` 两个弯引号）；
`docs/RELEASE-v1.7.1.md` 同一行写“20,992 → 21,034：新增 44 码位”，二者算术上不一致。

**处置**：v1.7.1 历史包不改；**当前 v1.7.2 = 21,034（42 个标点/数字/空格）**，已移除两个弯引号；
`docs/RELEASE-v1.7.2.md` 开篇已改为“基本区字形相同、码位从 44 收紧到 42”，不再把 v1.7.1 的 21,036 当当前口径。

## E11. 孔洞率不是质量指标（第三次同错，2026-11-14 定案）

**症状**：项目三次把“孔洞数”当质量门或缺陷率：
① 早期拿文楷拓扑判结构（E28 已否证）；② `71_holes` 的 `holes lost` 被写进发布清单；
③ 今天又做了“源 mask 两栏”，试图给孔洞一个可信口径。

**事实**：
- `四` 的囗左边本来不封口、`目/自` 的内横右侧顶到竖画——**写本本来就这样**（附原图核对）；
- 同一批 1,675 真迹，换三种去噪/分辨率口径，“真损失”在 **9 / 121 / 142** 之间摆动，
  同时产生 219–230 个“假新增孔”；
- 源 mask 是原始分辨率+阈值二值化，细笔画粘连；字体是 256px 渲染，细笔画易分开。
  两边分辨率不同，孔数差**无法归因**。

**裁决**：孔洞数**永不作为质量门、缺陷率或版本比较指标**。
`71_holes` 降级为诊断工具（`diagnostic_only: true`），只用于“看一眼有没有异常”，
不设阈值、不比较版本、不进质量卡、不进发布清单。真损失只能靠**看图**判（复核包）。

**关联**：D21（康熙项目，刻本同理）、E28（拓扑口径作废）、E9（跨字集相除作废）。

## E12. Real.ttf 与 Regular.ttf 的同字真字轮廓点结构不一致（2026-11-30 登记，待决策）

**症状**：发布承诺“Real 是 Regular 的真字子集”，但两个文件同一字的真字轮廓**点结构不同**：
`GuanGeKai-Regular.ttf` 的真字来自 `work/real_contours.jsonl` 缓存，`GuanGeKai-Real.ttf`
来自 `07_build_real.py` 从 `work/masks/` 重新描摹。每条轮廓相差 1 个隐式闭合点。

**实测（审计 2026-11-14，写 `/tmp` 复核）**：

```text
07 --reuse-contours（缓存）  → 5733ca42f8a389d2…（非发布字体）
07 重描摹（发布路径）        → bf278ab1631bdb0d…（= 发布 Real = release-a.json 记录）
逐字比较                      1,675/1,675 字的点结构不同（每个轮廓 +1 点）
128px 渲染                    12/1,675 字有像素差；最差 崇 IoU 0.99683、轉 0.99782，其余 ≤5 px
```

**机制**：`scripts/fontbuild.py` 的 `rec.moveTo(c["start"])` 直接传 list 类型；缓存路径的点是 `list`、
内存路径是 `tuple`，fontTools 的 `reversedContour()` 用 `!=` 判等时 `[x,y] != (x,y)` 恒真，
于是反向轮廓多插一个隐式闭合点。该行改为 `tuple(c["start"])` 后缓存路径可复现发布 Real 的哈希
（审计已实测，但**本轮不改代码、不重建**）。

**影响**：视觉不可见（≤5 px、IoU >0.996），但破坏“同字真字轮廓一致”的发布承诺；
`13_qa` 只比较 glyph/cmap 数量，`83_verify_ab_c.py` 只比哈希与计数，现有发布闸发现不了。

**当前状态（2026-11-30，W1 X-11）**：已做最小代码修复，**未重建、未重发**：

- `scripts/fontbuild.py` 把 `rec.moveTo(c["start"])` 改为 `tuple(c["start"])`，缓存路径不再多插闭合点；
- `scripts/13_qa.py` 新增 Real⊆Regular **归一化轮廓断言**：每字比较前丢弃“尾部回到起点的 lineTo”，
  当前两个发布制品 2,261/2,261 通过；缺字或真实轮廓变化仍会 ABORT；
- 两个已发布 TTF 未重建，因此点结构差异仍存在于历史制品中；现行发布流程仍按“Real 走重描摹、
  Regular 用缓存”执行（两条路径的哈希见 `data/release-a.json`）；
- 下次正式发版时用修复后的代码重建，并重算 Real/Regular 哈希、写回 `release-a.json` 与 DATA；
- 本次未重跑 `07`/`11`/`14`，所以 `build/`、`release/`、zip 哈希均未变。

**关联**：P0-2；B 线同类现象已在 `docs/DATA-B.md` 登记（B 发布链以缓存路径为准）。
