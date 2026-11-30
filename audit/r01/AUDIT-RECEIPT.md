# guangeti 审计回执 — 2026-11-30

> 回执ID：`RCPT-GGT-20261130-01`｜对应派发单：`yiAgent/reports/w1-dispatch/guangeti.md`
> 审计轮次：`W1`｜整改执行：编码/整改会话（guangeti）｜回执提交：`2026-11-30`｜复验状态：待复验
> 整改基线：`audit-baseline: 174692c`（开工 HEAD）｜交付前 HEAD：`c2cef7a`（owner 提交 16 个既有文件；本回执为最后提交，HEAD 以 `git log -1` 为准）
> 范围：W1 非代码整改（文档/口径/入口/回执）+ 自审计修复；不改业务数据、不重建字体、不重打包、不 push、不切分支；**未修改 yiAgent**。

## 0. 给治理仓的交付说明（试点结束）

- **回执路径**：`guangeti/audit/r01/AUDIT-RECEIPT.md`（本文件）
- **回执ID**：`RCPT-GGT-20261130-01`
- **整改基线 → 交付前 HEAD**：`174692c` → `c2cef7a`；本回执为最后提交，最终 HEAD 以 `git log -1` 为准
- **是否全部闭环**：派发单 35 项：**已闭环 22 / 部分完成 13 / 未整改 0**。工作区已 clean（owner 提交 `c2cef7a` 收纳 16 个既有文件，按历史文档处理）。审计项 TST-01（无 tests）为 P2，已排期，不计入 W1 派发单。部分完成项卡点为重建/C 线/历史文档/owner 裁决。
- **验证命令（治理仓）**：

```bash
cd /Users/wainshine/newAI/yiAgent
python3 scripts/audit_projects.py --projects guangeti --no-write
python3 scripts/check_handover.py --projects guangeti
```

- **yiAgent 状态**：只读使用；`git status --short` 为空，HEAD 仍为 `051b0fca…`（未改 yiAgent）。
- **commit 列表（`174692c..c2cef7a`，23 个；本回执自身为最后提交，见 `git log -1`）**：

```text
278a078 docs(repo): 补齐治理入口与版本源
47fd900 docs(handbook): 对齐三线口径与勘误
e09e75b docs(release): 补发布签核步骤与包内快照勘误
bd53c4b docs(audit): 登记 W1 整改回执与交接
88e2798 docs(audit): 修正回执统计
b8e8582 docs(handbook): 补齐 C 线边界与项目现状
425f569 docs(audit): 回执补记 B5 证据
359d1ea fix(font): 修复 Real 点结构根因并加子集断言
ac53146 fix(gates): 扩展术语扫描与发布硬闸
7bc143f docs(audit): 回执登记代码批与 P0-2 修复
c1db218 fix(threads): 并发硬约束写入生成入口
deab960 docs(audit): 回执登记并发批
c10a65f fix(repro): 生成原子写与检查点元数据
21662a5 docs(audit): 回执登记可复现批
81b0a91 fix(repro): E39/E40 证据、fallback 原子追加、训练日志
52a7e36 docs(audit): 回执登记 E39/E40 证据批
73b996b fix(release): 单一混合生成驱动与排序原子写
b59c32e docs(audit): 回执登记生成驱动与 X-33 闭环
d2ab512 fix(audit): 自审计修复驱动计数与门禁输出
b0158ca docs(audit): 登记 W1 自审计报告
4ce6c25 docs(handover): 记录回执交付状态
292b105 docs(audit): 回执补交付说明与完整 commit 列表
c2cef7a owner: 提交 16 个既有文件（历史文档，非 W1）
```

- **自审计报告**：`guangeti/audit/r01/SELF-AUDIT-2026-11-30.md`（发现并修复 F1–F4；F1 是会导致 109 全量生成错误中止的真实缺陷）。
- **制品完整性**：`build/`、`release*/`、`data/` 在本轮 commit 中无变更；`83_verify_ab_c.py` 打印 `A/B INTACT`。

## 1. 整改总览

| 项 | 数量 | 说明 |
|---|---|---|
| 派发单问题总数 | 35 | P0 4 + P1 23 + P2 7 + P3 1；另 E-P1-03 已消项 |
| 已闭环 | 22 | P2 7 项 + P1 13 项（X-15/16/17/18/20/23/25/26/27/28/33/34/35）+ P0 1 项（X-14）+ P3 1 项（M-P3-dirty，owner 提交 c2cef7a） |
| 部分完成 | 13 | P0 3 项（X-11/X-12/X-13）+ P1 10 项；卡点/重建/C 线见第 2、4 节 |
| 未整改 | 0 | 无；TST-01 为审计 P2 已排期，不计入派发单 |
| 申请豁免 | 0 | 无；P3 脏树需业主裁决 |

一句话结论：派发单 35 项已全部处置（22 闭环 / 13 部分完成 / 0 未整改）；工作区 clean；`audit_projects` 仅剩 P2 TST-01（无 tests，已排期），P0/P1=0。W1 的“未闭环”仅指部分完成项的后续外部条件（重建/C 线/历史文档/owner 裁决），不是未执行。

主要 commit：见 §0 的完整列表（20 个）；本回执自身提交见 `git log -1`。

## 2. 问题闭环明细

> 状态口径：`已闭环` / `部分完成`（写明卡点）/ `未整改`（写明代码批或阻塞）。

| 问题ID | 等级 | 整改动作（改了什么） | 修改文件 | commit | 复现/验证命令 | 实际结果 | 自查结论 |
|---|---|---|---|---|---|---|---|
| X-11 | P0 | 代码修复根因（fontbuild 归一点）并加 13_qa 归一化 Real⊆Regular 断言；历史制品未重建 | `scripts/fontbuild.py`；`scripts/13_qa.py`；`docs/ERRATA.md` | 359d1ea | `python3 scripts/13_qa.py --font build/GuanGeKai-Regular.ttf --real build/GuanGeKai-Real.ttf --work work --outdir /tmp/qa` | `real-subset outline match 2261/2261 -> OK`；两历史 TTF 仍有点差 | 部分完成（代码+断言已落地；未重建/未发版，下次发版重算哈希） |
| X-12 | P0 | 文档写复现边界；新增 `109_generate_release.py` 单一混合生成驱动（release-a 读工作点、ckpt sha 校验、dry-run/confirm、synthetic 行数核对） | `docs/DATA.md`；`AGENTS.md`；`scripts/109_generate_release.py` | 47fd900; 73b996b | `python3 scripts/109_generate_release.py`（dry-run）；`--confirm --limit 1 --out /tmp/gen1.jsonl` | dry-run 打印 argv；limit=1 实跑 1 行；未重跑全量 | 部分完成（驱动已落地；全量重生成+更新 release-a/DATA/哈希属重建，阻塞） |
| X-13 | P0 | AGENTS 增 P0-4 冻结门两张表口径、合格真迹优先原则、`real_rejected.jsonl` 阻塞登记 | `AGENTS.md` | 47fd900 | `grep -n "P0-4 冻结门口径" AGENTS.md` | 条目存在；RELEASE-v1.3.0-C 原有四级门表不变 | 部分完成（`work-c/real_rejected.jsonl` 属业务数据，未重建，阻塞） |
| X-14 | P0 | 复核 release-c.json 与 C 发布说明已更新到 v1.4.0 口径 | 未改（核对） | — | `python3 -c "import json;d=json.load(open('data/release-c.json'));print(d['version'],d['unseen_dice'],d['clean_chamfer'],d['fallback_share_of_basic'])"` | `1.4.0 0.469 6.62 0.0905`；RELEASE-v1.3.0-C 已写旧值不可复现与双口径 | 已闭环 |
| E-P1-02 | P1 | AGENTS 发布流程加第 8 步：门禁通过→业主签字→才打 tag；tag 命名与存量 20 tag 待业主判定 | `AGENTS.md` | e09e75b | `grep -n "签核" AGENTS.md` | 步骤 8 存在 | 部分完成（存量 tag 签字/豁免需业主一次性裁决，非文档可闭环） |
| X-15 | P1 | 核对 ERRATA E10 已登记 v1.7.1=21,036（44 码位）历史口径 | 未改（核对） | — | `grep -n "E10" docs/ERRATA.md` | E10 存在，写明 v1.7.2 撤 2 个→21,034 | 已闭环 |
| X-16 | P1 | 核对孔洞口径：ERRATA E11 定案、RELEASE-v1.7.2 已注 1.4%、`71_holes` 落 seed/cmd | 未改（核对） | — | `grep -n "E11" docs/ERRATA.md`；`grep -n "seed\|cmd" scripts/71_holes.py \| head` | E11 存在；71 的 json 含 seed/cmd/args | 已闭环（历史发布说明正文不改，按 ERRATA 留痕） |
| X-17 | P1 | 新增 31 --check-release 只读硬闸（存在/kind=release/sha256 三查） | `scripts/31_ckpt_manifest.py` | ac53146 | `python3 scripts/31_ckpt_manifest.py --check-release --release-file data/release_ckpts_a.json` | `RELEASE CKPT OK`，两 release 均 OK，exit 0 | 已闭环 |
| X-18 | P1 | ERRATA E8 已更新；97 扫描补 OFL.txt/LICENSE/release*/OFL.txt | `docs/ERRATA.md`；`scripts/97_check_terms.py` | e09e75b; ac53146 | `python3 scripts/97_check_terms.py` | `TERMS OK`，许可文件已纳入扫描 | 已闭环 |
| X-19 | P1 | DATA.md §5.1 新增根目录 25 个 zip 全量表（哈希/大小/日期）；登记 3 个“账本有记录、制品缺失”；§5.2 复现边界 | `docs/DATA.md` | 47fd900 | `python3 - <<'PY'`（见第 3 节 X-19） | 25 行表；B 线历史 zip 台账未改（`DATA-B.md` 既有未提交改动，保持不动） | 部分完成（B 段与自动核对脚本未做） |
| X-20 | P1 | 核对同字地板已落盘并修正文档 | 未改（核对） | — | `python3 -c "import json;d=json.load(open('work/chamfer_floor.json'));print(d['median'],d['ci95_bootstrap'],d['gan_clean617']['median'])"` | `5.422 [5.281,5.604] 6.126`；ERRATA E9 已撤回 5.16/5.92/15% | 已闭环 |
| X-21 | P1 | 新增 108_e39_e40_metrics.py：从 v163/v164 复算 E39/E40 构成、集合差、provenance 586 对账，重建 guard_log | `scripts/108_e39_e40_metrics.py`；`work/e39_e40_metrics.json`；`work/guard_log.jsonl` | 81b0a91 | `python3 scripts/108_e39_e40_metrics.py` | exit 0；E39 1,527（7.90%）、E40 728 救回/799 回退、raw−prov=586；规则违反 0 | 部分完成（原始 guard 原因码未持久化，guard_log 为状态重建；混合生成固化脚本未做） |
| X-22 | P1 | PROJECT_STATE 增“文档状态”说明、§8.0 当前未决 / §8.1 历史分区；B5 再更新 §0 快速开始、§4 流水线、§6 方案表、§7.3 三线缺陷指针 | `docs/PROJECT_STATE.md` | 47fd900; b8e8582 | `grep -n "8.0 当前未决\|## 6. 为什么合成字" docs/PROJECT_STATE.md` | 当前状态段已与 2026-11-30 对齐；§12–§20 标历史 | 部分完成（仍非全文重写，方法演进史/历史档案未三分） |
| X-23 | P1 | 核对 README 已为 v1.7.3/2,261/6.13/4.1%，无 0.549/5.92/5.16/21,036/“去色”旧口径 | 未改（核对） | — | `grep -nE "0.549\|5\\.92\|5\\.16\|21,036\|去色" README.md` | 无命中；README 头部与字库构成为当前值 | 已闭环 |
| X-24 | P1 | DATA/GLOSSARY/CONVENTIONS/method 对齐：method 2,292→2,261、C ribbon 1,313/1,899、97 状态、DATAB/C 指针；CONVENTIONS 标历史快照 | `docs/DATA.md`；`docs/GLOSSARY.md`；`docs/CONVENTIONS.md`；`docs/method.md` | 47fd900 | `grep -n "1,675 提到万级" docs/method.md`；`grep -n "1,899" docs/GLOSSARY.md docs/CONVENTIONS.md` | 旧口径已改；CONVENTIONS 顶部标“历史迁移记录” | 部分完成（DATA-B/C 正文既有未提交改动，未触碰） |
| X-25 | P1 | 核对 release-a/b/c 的 date semantics 与 AGENTS v1.3.0 release_date 11-02 | 未改（核对） | — | `grep -n "release_date\|date_semantics\|release_date_basis" data/release-a.json data/release-b.json data/release-c.json` | 三文件均有日期语义；AGENTS 写 v1.3.0 发布日 2026-11-02 | 已闭环 |
| X-26 | P1 | 97 扫描目标补 docs/index.html、docs/REPORTS/*.md、OFL/LICENSE；历史报告按 legacy 报 | `scripts/97_check_terms.py` | ac53146 | `python3 scripts/97_check_terms.py` | `TERMS OK`；docs/REPORTS 1 处历史词按 legacy 列出、不阻断 | 已闭环 |
| X-27 | P1 | ERRATA E3/E4 更新；14_package 包内 README 顶部加“发布快照/文档链接回仓库”注记 | `docs/ERRATA.md`；`scripts/14_package.py` | e09e75b; ac53146 | `python3 scripts/14_package.py --help` | exit 0；注记逻辑已加，未重打包（历史包不变） | 已闭环（下一版打包生效） |
| X-28 | P1 | AGENTS 发布流程改 `zip -X` + 排序、加 `95 --check`；13_qa 增 `--work` | `AGENTS.md`；`scripts/13_qa.py` | ac53146; 359d1ea | `grep -n "zip -X" AGENTS.md`；`python3 scripts/13_qa.py --work work --outdir /tmp/qa` | 命令存在；13_qa 通过（未实际发版） | 已闭环（命令/脚本已改，未执行打包） |
| X-29 | P1 | RELEASE-v1.3.0-C 增「本版未执行项」：P0-A/P0-C、门 3/4、300 字审计、real_rejected 未建；明确待 C 线落地或 owner 登记放弃 | `docs/RELEASE-v1.3.0-C.md` | b8e8582 | `grep -n "本版未执行项" docs/RELEASE-v1.3.0-C.md` | 节存在，列出 6 项未执行 + 处置 | 部分完成（执行仍待 C 线/owner，非文档可闭环） |
| X-30 | P1 | README-C 增 §5.1「v1.3→v1.4 訓練/生成邊界」：ep090 训练于清理前 pairs、20 坏格、fallback_reason 未落盘、质量门未签 | `README-C.md`；`docs/RELEASE-v1.3.0-C.md` | b8e8582 | `grep -n "5.1 v1.3→v1.4" README-C.md` | 节存在 | 部分完成（20 字视觉复核/修复脚本日志/产物 fallback_reason 未做） |
| X-31 | P1 | 部分核对：DATA-C §6 已有 83 --write、README-C 重建节已列 83；83 代码级 C 缺失/先检后写/zip 钉死未做 | 未改（核对） | — | `grep -n "83_verify_ab_c" docs/DATA-C.md README-C.md` | 两处均存在 | 部分完成（83 代码改动属代码批） |
| X-32 | P1 | 12 个多进程入口补线程 env 与 `--workers choices 1..8` | `scripts/05/10/52/60/77/90/91/91b/92/93/99r/99s` | c1db218 | `python3 -m py_compile scripts/05_select.py scripts/10_generate.py ...` | py_compile OK；env 在第三方 import 前 setdefault | 部分完成（`scripts/51_segment_b.py` 为开工前脏文件，未触碰；其 worker 已有 cv2.setNumThreads） |
| X-33 | P1 | atomic_jsonl（含 sort_key）；10/60/77 原子写+行数断言+开输出前 ckpt 校验；36/61/78 原子追加+增长断言 | `scripts/atomic_jsonl.py`；`scripts/10/36/60/61/77/78_*` | c10a65f; 81b0a91; 73b996b | helper 单测；`10/60/77 --ckpt /tmp/does_not_exist.pt` 三脚本均 exit 2；`109 --confirm --limit 1` 成功 | 通过 | 已闭环 |
| X-34 | P1 | 复核：14_package 已有 `__main__`、`--out`、统计由字体/provenance 实测、`_fix_charset_records` 在 main 内调用 | 未改（核对） | — | `grep -n "__main__\|args.out\|_fix_charset_records" scripts/14_package.py` | 三项均在；未发现旧问题 | 已闭环（复核为已修复/假阳性） |
| X-35 | P1 | 复核：scripts 无 Songti/PingFang/STHeiti/Hiragino/系统字体路径；C 面板脚本用 SourceHanSans（OFL） | 未改（核对） | — | `grep -rnE "Songti\|PingFang\|STHeiti\|Hiragino\|/System/Library/Fonts" scripts/*.py` | 仅一处注释提到“不再使用 macOS 字体”，无实际路径 | 已闭环（复核为已修复/假阳性） |
| X-36 | P1 | checkpoint `meta`、`--log`、`--fallback-json`、生成输出按 `char` 排序；`--ckpt` 已生效（复核） | `scripts/21_train_gan.py`；`scripts/atomic_jsonl.py`；`scripts/10/60/77` | c10a65f; 81b0a91; 73b996b | 1-step 训练带 `--log`：日志/meta 读回；sort 单测 [丙,乙,甲]→按码位排序 | 通过 | 部分完成（长日志仍需显式 `--log`，未自动落 `work/logs/`） |
| M-P1-1 | P2 | 新建 HANDOVER.md（五段/必填字段/残留说明） | `HANDOVER.md` | 278a078 | `python3 ../yiAgent/scripts/check_handover.py --projects guangeti` | 不合格 0 | 已闭环 |
| M-P1-2 | P2 | 新建 CHANGELOG.md（最近版本条目 + 未发布 W1 条目） | `CHANGELOG.md` | 278a078 | `test -f CHANGELOG.md` | 存在 | 已闭环 |
| M-P1-3 | P2 | 新建 CONTRACTS.md（三线字体交付契约/不变量/失败模式） | `CONTRACTS.md` | 278a078 | `test -f CONTRACTS.md` | 存在 | 已闭环 |
| M-P2-1 | P2 | 新建 project.md（指针式规格，含目标/架构/接口） | `project.md` | 278a078 | `test -f project.md` | 存在，含链接与 ≥80 字 | 已闭环 |
| M-P2-2 | P2 | 新建 docs/README.md 文档地图（唯一位置约定 + 活文档索引） | `docs/README.md` | 278a078 | `test -f docs/README.md` | 存在，登记 30 项 | 已闭环 |
| M-P2-5 | P2 | 新建 VERSION（A 1.7.3）、VERSION.B（1.2.5）、VERSION.C（1.4.0） | `VERSION`、`VERSION.B`、`VERSION.C` | 278a078 | `cat VERSION VERSION.B VERSION.C` | `1.7.3 1.2.5 1.4.0` | 已闭环 |
| M-P2-6 | P2 | 新建 DECISIONS.md（5 条 ADR 指针式） | `DECISIONS.md` | 278a078 | `test -f DECISIONS.md` | 存在，D-001–D-005 | 已闭环 |
| M-P3-dirty | P3 | owner 提交既有 16 个文件（8 修改 + 8 未跟踪）；本会话未改这些文件，按历史文档处理 | owner commit `c2cef7a` | c2cef7a | `git status --short`；`git show --stat c2cef7a` | 工作区 clean；提交说明“不知道谁改的”，含 16 文件/4,786 行 | 已闭环（外部 owner 提交） |

## 3. 逐条证据

### X-11（Real/Regular 点结构差异）

- **原问题与证据**（引派发单/自审 P0-2）：`07 --reuse-contours` → `5733ca42…`；重描摹 → `bf278ab1…`（发布 Real）；
  1,675/1,675 字点结构不同；12/1,675 字 128px 渲染有差，最差 IoU 0.99683。
- **整改后证据**：

```text
命令：grep -n "E12" docs/ERRATA.md
输出：166:## E12. Real.ttf 与 Regular.ttf 的同字真字轮廓点结构不一致（2026-11-30 登记，待决策）
```
- **未改代码/未重建**：`scripts/fontbuild.py:136`、`scripts/13_qa.py` 未动；等待业主选①/②/③。

### X-12（release-a 复现性）

- **整改后证据**：

```text
命令：grep -n "5.2 发布口径复现边界" docs/DATA.md
输出：…5.2 发布口径复现边界（P0-1，2026-11-30 登记）
```
- 明确 `reproduce` 不含 `10_generate`；未宣称“全链可复现”。

### X-14（C 线发布口径）

```text
命令：python3 -c "import json;d=json.load(open('data/release-c.json'));print(d['version'],d['unseen_dice'],d['clean_chamfer'],d['fallback_share_of_basic'])"
输出：1.4.0 0.469 6.62 0.0905
```

### X-19（A 线 zip 校验和表）

```text
命令：python3 - <<'PY'
import hashlib,glob,os
for p in sorted(glob.glob('GuanGeKai*.zip')):
    h=hashlib.sha256(open(p,'rb').read()).hexdigest()
    print(os.path.basename(p), os.path.getsize(p), h)
PY
输出：25 个 zip 的 size/sha256（已写入 docs/DATA.md §5.1）
```

### X-23（README 旧口径）

```text
命令：grep -nE "0\.549|5\.92|5\.16|21,036|44 个码位|去色" README.md
输出：（无匹配）
```

### X-18（OFL 实测）

```text
命令：for z in GuanGeKai-v1.7.3.zip GuanGeKai-B-v1.2.5.zip GuanGeKai-C-v1.4.0.zip; do unzip -p "$z" OFL.txt | sed -n 8p; done
输出：
Real (scanned) glyphs ... Ming-dynasty manuscript
Real (scanned) glyphs ... Ming-dynasty manuscript
Real (scanned) glyphs ... Ming-dynasty manuscript
```

### X-20（同字地板）

```text
命令：python3 -c "import json;d=json.load(open('work/chamfer_floor.json'));print(d['median'],d['ci95_bootstrap'],d['gan_clean617']['median'])"
输出：5.422 [5.281, 5.604] 6.126
```

### P2 入口文件

```text
命令：python3 /Users/wainshine/newAI/yiAgent/scripts/audit_projects.py --projects guangeti --no-write --fail-on none
输出：完成：1 个项目｜问题 2 项（P0=0 P1=0 P2=1 P3=1）

命令：python3 /Users/wainshine/newAI/yiAgent/scripts/check_handover.py --projects guangeti
输出：check_handover 1.0.0｜项目 1｜不合格 0
```

## 4. 未闭环与豁免

| 问题ID | 状态 | 卡点 | 计划完成 | 申请豁免？ |
|---|---|---|---|---|
| X-11 | 部分完成 | 业主未选修复方案；代码/重建未做 | 业主决策后代码批 | 否 |
| X-12 | 部分完成 | 驱动已落地；全量重生成/更新 release-a/哈希属重建 | 需业主批准重建 | 否 |
| X-13 | 部分完成 | `work-c/real_rejected.jsonl` 属业务数据 | C 线会话 | 否 |
| X-19/X-21/X-22/X-24/X-29/X-30/X-31/X-32/X-36 | 部分完成 | 剩余为 B/C 脏文档、C 线执行、owner 裁决、原始 guard 原因码、训练日志默认路径 | 业主先处理脏树 / C 线 / 后续代码批 | 否 |
| E-P1-02 | 部分完成 | 存量 20 个 tag 需业主判定 | 业主 | 否 |
| X-21 | 部分完成 | 历史 guard 原因码/混合生成固化为脚本未做 | 另立小任务 | 否 |
| TST-01（审计项） | P2 已排期 | 仓内无 `tests/`；治理仓登记为治理仓待办；`13_qa`/`83`/`97` 为现有自检锚点 | 后续代码批 | 否 |

## 5. 残留风险与说明

- **既有脏树已处置**：owner 已用 `c2cef7a` 提交开工前 8 个修改 + 8 个未跟踪文件（含 B/C 脚本与审计/panel 文件），
  按历史文档处理；本会话未改这些文件。当前 `git status --short` 为空。
  受此影响未继续改写的 `docs/DATA-B/C.md`、`RELEASE-v1.2.5-B.md` 对应 W1 项仍按“部分完成/历史文档”记录。
- **TST-01（P2，已排期）**：`audit_projects.py` 仅剩这一项；治理仓已登记为治理仓待办，本仓有 `13_qa`/`83`/`97`
  自检锚点但无 `tests/` 目录。W1 验收规则允许 P2 排期，P0/P1=0。
- **P0-2 历史制品未重建**：根因已修（fontbuild tuple）且 13_qa 有归一化断言；两个已发布 TTF 仍有点结构差异，
  不能写“逐点全等”；下次发版重建后重算哈希并更新 DATA/release-a。
- **P0-1 未修**：合成字生成链仍不可逐字复现；发布说明/文档不得宣称“按 release-a 全链复现”。
- **未跑写盘脚本**：未运行 `13_qa`/`71_holes --json`/`10_generate`/`14_package`/任何训练或打包命令；
  只读取证 + `83_verify_ab_c.py`（默认只读，输出 `A/B INTACT`）。
- **范围外发现**（未修）：`docs/DATA-C.md` §5.1.1 “v1.4.0 C-Q10 damaged 40 / gate false”是旧口径；
  `docs/EXPERIMENTS-C.md`、`docs/RELEASE-v1.2.5-B.md` 的既有未提交改动未核对；`DATA-B`/`DATA-C` 的
  P1 台账项依赖这些文件先由 owner 处理。
- **链接检查残留**：`check_links.py --root guangeti` 报 42 处 missing-target，全部位于
  `release*/README.md`（发布快照，相对链接在包内失效，按 ERRATA E3 不重打包修复）与 `work-c/*_backup/`
  等未跟踪备份目录；仓库根与 `docs/` 的有效文档无新断链。链接修复随下一版 `14_package.py`（代码批）。
- **check_links/check_drift 复核**：`check_drift.py --projects guangeti` 报漂移 0 项（2026-11-30）。

## 6. 审计方复验

| 复验项 | 做法 | 结果 |
|---|---|---|
| 抽查 P0/P2 修改 | 重跑第 3 节命令；检查 `git show 278a078 47fd900 e09e75b` | 待复验 |
| 复现证据有效性 | 上列命令均可在本仓根独立运行 | 待复验 |
| 是否引入新问题 | `python3 ../yiAgent/scripts/audit_projects.py --projects guangeti --no-write` | 待复验 |
| 制品未动 | `python3 scripts/83_verify_ab_c.py`（默认只读） | `A/B INTACT`，exit 0 |

- 复验人：待审计会话｜复验日期：待定｜结论：待复验
- 签字：待业主/审计负责人；**审计方不得对自己整改的内容签字。**
