# guangeti 审计回执 — 2026-12-13（2026-12-14 复核）

> 回执ID：`RCPT-GGT-20261213-01`｜对应报告ID：`none`（业务仓自服务自审 L1，无治理侧 AUD 报告；**自审不替代 L2**）
> 审计轮次：`review-1213`｜整改执行：`lead`（DSH 项目主会话，自审→自修→自验；未启用子智能体）｜回执提交：`2026-12-13`｜复核：`2026-12-14`｜复验状态：**部分未通过**（A-01 P0 待业主书面批准；A-13 历史 tag 待业主决策）
> 整改基线：`audit-baseline: 99518d5`（本轮自审对象 commit；上一轮回执 [audit/r02/AUDIT-RECEIPT.md](../r02/AUDIT-RECEIPT.md)）｜整改提交：`58c4398`；本轮复核提交：`d6fe1d4`；回执回填提交见 HEAD（`git log -1`）
> 自检：`project_selfcheck.py --project guangeti --history --run-tests --json` → `result=FAIL`，仅 `check_secrets` 失败（`.env`）；`audit_evidence_dir` exit 0；`dirty=false`
> 关联：[AGENTS](../../AGENTS.md)、[HANDOVER](../../HANDOVER.md)、[CONTRACTS](../../CONTRACTS.md)、[CHANGELOG](../../CHANGELOG.md)、[W2 回执](../r02/AUDIT-RECEIPT.md)

## 0. 范围与方法

- **注册/监控**：`registry/projects.yaml` 有 `guangeti`（T1、A0、`health: warn`，无 `monitored: false`），按监控仓使用 `project_selfcheck.py`，未用只读脚本冒充未接入。
- **对象**：自审对象 commit `99518d5`（2026-12-01 W2 回执提交）；整改已按 GIT-14 本地提交（不 push），回执随整改提交落盘。
- **2026-12-14 复核范围**：回执未闭环项 A-01 + 本仓 Git 规则；读取 yiAgent `D-031`/`D-032`/`D-033`、`docs/04` GIT-08、`docs/05` A4.3。
- **D-031 证据合规**：`audit_evidence_dir` exit 0（无 `evidence/` 目录）；`audit/review-1213/`、`r01`、`r02` 文件数分别为 1/2/1，未按检查项拆小文件。
- **tag 盘点**：20 个 tag 均为 lightweight（`objecttype=commit`、无 tagger），无 annotated/signed，均不在 HEAD；按 VER-14 不移动/删除，列决策请求（A-13）。
- **凭据口径**：`.env` 为真实 key，非误报；未使用 `--exclude`，未读取/未打印内容。
- **覆盖维度**：D1 文档/交接、D2 需求覆盖（`project.md` G-1～G-4 有验收方式；A0 不强制 REQ 台账）、D3 代码质量（`compileall`/`git diff --check`/残留调试语句抽样）、D4 测试门禁（9 用例 + `check_test_gate --run`）、D5 数据/产物（`13_qa`、`83`、`31`、`SHA256SUMS`）、D6 契约（`CONTRACTS.md` + 跨仓边界 0）、D7 隐私与安全（`check_secrets` 工作区 + 历史）、D8 版本/变更记录、D9 资源与并发约束（未跑重负载）、D10 可维护性与交接。
- **边界**：未改 `build/`、`release*/`、`data/`、字体/zip/校验和；未改 `yiAgent`/registry；git 仅本地 `add`/`commit`（作者 `yiAgent`，不 push/pull）；`13_qa`/自检的写盘只在 `/tmp`。
- **方法**：`project_selfcheck.py --json` + `audit_projects.py` + `check_handover`/`check_drift`/`check_claims` + 只读脚本 + 实测复现；结论为自审，L2 由治理侧独立执行。

## 1. 整改总览

| 项 | 数量 | 说明 |
|---|---|---|
| 报告问题总数 | 13 | A-01～A-13（A-11～A-13 为 2026-12-14 复核追加；无治理侧报告，编号由本轮自审定义） |
| 已闭环 | 11 | A-02～A-12，逐条见第 2/3 节 |
| 部分完成 | 0 | — |
| 未整改 | 2 | A-01：`.env` P0，待业主书面批准；A-13：历史 tag 待业主决策 |
| 申请豁免 | 0 | 无；A-01 不申请豁免，按业主侧风险项登记 |

一句话结论：本轮自审发现 13 项；A-02～A-12 已修并复跑通过；A-01（P0，`.env`）待业主书面批准，A-13（P2，历史 tag）待业主决策。除 `.env` 外机器门禁 0 错、工作区 clean；自审结论不替代 L2。

## 2. 问题闭环明细

| 问题ID | 等级 | 整改动作（改了什么） | 修改文件 | commit | 复现/验证命令 | 实际结果 | 自检结论 |
|---|---|---|---|---|---|---|---|
| A-01 | P0（D7） | 未整改：`.env` 含真实 key；影响面已核（未跟踪/无历史/已被 ignore/0600）；**未读取、未打印、未删除、未修改、未使用 `--exclude`**；待业主书面批准后再轮换/删除 | 无 | — | `git ls-files -- .env`；`git log --all --format=%h -- .env`；`git check-ignore -v .env`；`stat -f '%Sp %z' .env`；`check_secrets --path . --history` | 跟踪 0；历史 0；ignore `.gitignore:47:.env`；`-rw------- 120B`；扫描 critical=1/high=1（`sk-…`，打码），无历史新增命中 | **待业主（未闭环）** |
| A-02 | P2（D1/D10） | HANDOVER 按模板补 `session-id`/`writer/until`/`下一步执行者`/`未提交改动明细`；`audit-round` 改 `review-1213`、`audit-baseline` 由报告路径改为 commit `99518d5`；刷新 HEAD/验证/待办/下一步；修正“3.”重复编号 | `HANDOVER.md` | 58c4398 | `grep -nE "session-id\|writer/until\|audit-round\|audit-baseline\|未提交改动明细" HANDOVER.md`；`check_handover.py` | 第 5/6/8/24 行命中；`不合格 0` | 已闭环 |
| A-03 | P2（D1） | AGENTS 顶部补 `HANDOVER.md` 必读指针；删除“当前计划见 PLAN-v1.5”与后文“PLAN-v1.5 为历史计划”的自相矛盾；当前阶段由 2026-11-30 W1 刷新到 2026-12-13 review-1213 | `AGENTS.md` | 58c4398 | `grep -n "HANDOVER.md\|当前阶段\|当前计划见" AGENTS.md` | 第 5/114/148 行命中，语义一致 | 已闭环 |
| A-04 | P2（D1） | 文档地图补 `audit/r02`、`audit/review-1213` 两行；AGENTS/CHANGELOG 日期刷到 2026-12-13；补 `PROMPT-SHIJI`/`PROMPT-YONGLE` 与 docs 根历史发布说明两行 | `docs/README.md` | 58c4398 | `grep -n "r02\|review-1213\|PROMPT-SHIJI\|2026-12-13" docs/README.md`；`check_links.py` | 第 84/85/89 行命中；活文档断链 0 | 已闭环 |
| A-05 | P3（D1） | 修正两处文档 claim 路径：`docs/DATA-B/C.md` → `docs/DATA-B.md` / `docs/DATA-C.md`；不存在的 `docs/RELEASE-v1.2.0-B.md` → `docs/releases/RELEASE-v1.2.1-B.md`（v1.2.0 变更并入该说明） | `docs/DATA.md`；`docs/EXPERIMENTS-B.md` | 58c4398 | `python3 ../yiAgent/scripts/check_claims.py --root .` | 整改前 `错误 2`；整改后 `错误 0｜警告 0` | 已闭环 |
| A-06 | P3（D1） | README 文档索引把 `docs/PLAN-v1.5.md` 从“想知道下一步的人”改为“**歷史**：M0–M3 已完成；當前計劃見 AGENTS”，与 AGENTS/文档地图口径一致 | `README.md` | 58c4398 | `grep -n "PLAN-v1.5" README.md`；`97_check_terms.py` | 第 118 行改为歷史；`TERMS OK` | 已闭环 |
| A-07 | P3（D8） | CHANGELOG 补记 `audit/r02/AUDIT-RECEIPT.md` 与 `audit/review-1213/AUDIT-RECEIPT.md`，并登记本轮 HANDOVER/AGENTS/文档地图/claim/门禁修正 | `CHANGELOG.md` | 58c4398 | `grep -n "r02\|review-1213" CHANGELOG.md` | 第 20/21/35/44/45 行命中 | 已闭环 |
| A-08 | P3（D3/D4） | `check_doc_numbers.py` 的 A/B zip 哈希基准原为 v1.7.2/v1.2.4 旧值却标 `release-a/b.json`；改为从 `data/release-*.json` 派生，消除副本漂移 | `audit/tools/check_doc_numbers.py` | 58c4398 | `grep -n "A zip\|B zip\|C zip" audit/tools/check_doc_numbers.py`；`bash scripts/check.sh` | 第 122–124 行均为 `vals[...]` 派生；`DOC NUMBERS OK`、`GATE OK` | 已闭环 |
| A-09 | P3（D8/D10） | 按业主 2026-12-13 澄清（只禁 `pull`/`push`、不禁止本地 commit）提交本轮整改；作者 `yiAgent`，body 带问题ID与 GIT-14 trailer，不 push | 9 个路径（8 改 + 回执） | 58c4398 | `git status --short`；`git show -s --format='%an%n%B' 58c4398` | 工作区 clean；author `yiAgent`；`AI-Harness`/`AI-Model` trailer 齐全 | 已闭环 |
| A-10 | P2（D10） | AGENTS/OPERATING 原写“不要执行任何 git 写操作”，与业主澄清（只禁 pull/push）不一致；改为只禁 `pull`/`push`/`reset`/`checkout`/改历史，授权整改/编码会话按 GIT-14 本地 commit | `AGENTS.md`；`audit/OPERATING.md` | 58c4398；OPERATING 同步 d020041 | `grep -n "git 操作" AGENTS.md`；`grep -n "git" audit/OPERATING.md`；`git show -s --format='%an%n%B' 58c4398` | AGENTS 第 13–15 行、OPERATING 第 20/23–24/45 行为新规则；提交身份/ trailer 合规 | 已闭环 |
| A-11 | P2（D5/GIT-01） | `.gitignore` 补通用 `models/`、`weights/`、`*.pt`/`*.pth`/`*.ckpt`/`*.onnx`/`*.safetensors`/`*.npy`/`*.npz`/`*.pkl`/`*.pickle`/`*.log` 兜底；核对无 tracked-but-ignored | `.gitignore` | d6fe1d4 | `git check-ignore -v models/ weights/ a.pt …`；`git ls-files -ci --exclude-standard` | 12 类均命中 `.gitignore:40–51`；tracked-but-ignored 0 | 已闭环 |
| A-12 | P2（D10） | AGENTS/OPERATING 补 D-032 口径：不要求 GitHub CLI、GitHub Desktop 可用、pull 不是 commit 前置 | `AGENTS.md`；`audit/OPERATING.md` | d6fe1d4 | `grep -n "GitHub Desktop\|pull 不是" AGENTS.md audit/OPERATING.md` | 两文件均命中；无“必须 pull”残留 | 已闭环 |
| A-13 | P2（D8） | 未整改：20 个历史 tag 全为 lightweight、旧命名 `v1.x`、均不在 HEAD；VER-12 要求 annotated + 多产品线 `<product>-vX.Y.Z`；按 VER-14 不移动/删除，列决策请求 | 无 | — | `git for-each-ref refs/tags …`；`python3 ../yiAgent/scripts/check_release.py --repo /Users/wainshine/newAI/guangeti` | 20 个 `objecttype=commit`、0 annotated、0 在 HEAD；`check_release` 阻断 tag v1.7.3 非 annotated + 缺 `docs/releases/v1.7.3/` | **待业主决策** |

## 3. 逐条证据

### A-01（`.env` 含真实 key，P0/D7）

- **原问题与证据**：`project_selfcheck --json --history` 的 `check_secrets` 返回 exit 1，`3 项风险（medium=1, critical=1, high=1）`，命中 `.env:1` 的 OpenAI 风格 key（打码 `sk-4************fd`）；文件未跟踪、已被 `.gitignore` 覆盖。同类问题 W2 已登记 `W2-SEC-01`。
- **影响面（2026-12-14 复核）**：
  - **入库**：`git ls-files -- .env` 0 条；`git log --all -- .env` 0 个提交；无 LFS/附件引用。
  - **可达/权限**：本地文件 `-rw------- 120B`，仅 owner 可读；已被 `.gitignore` 忽略，无 git 远端传播路径；未发现日志/文档复制该值。
  - **暴露面**：不能确认该 key 是否仍有效（未联网验证）；无证据表明已外泄。按 SEC-01 仍按 P0 处理，不因“未入库”降级。
  - **处置边界**：轮换/删除需业主书面批准；本会话不读取、不打印、不删除、不改文件；**非误报，未使用 `--exclude`**。
- **只读核对**：

```text
命令：git ls-files -- .env
输出：（空）
命令：git log --all --format=%h -- .env
输出：（空）
命令：git check-ignore -v .env
输出：.gitignore:47:.env	.env
命令：stat -f '%Sp %z' .env
输出：-rw------- 120
命令：python3 ../yiAgent/scripts/check_secrets.py --path . --history --fail-on high
输出：工作区 3 项（critical/high/medium 同源 .env）；历史扫描无新增命中
时间：2026-12-14 03:15
```

- **整改后证据**：未改文件；未读取/未打印明文；未使用 `--exclude`。凭据处置属业主书面批准，见 §4。
- **回归测试**：不适用（不触碰凭据文件）。
- **关联变更**：CHANGELOG 无安全修复条目（未修）；HANDOVER `known_gaps` 与 §3.2 坑表已登记。

### A-02（HANDOVER 轮次/字段/基线不符合模板）

- **原问题与证据**（整改前 `99518d5`）：`audit-round: W2`；`audit-baseline` 为 `yiAgent/reports/w2-scan/prompts/guangeti.md`（模板要求本轮 commit sha）；HEAD 写 `fa7938a`（实际已到 `99518d5`）；“最近完成的事”出现两个 `3.`；缺 `session-id`/`writer/until`/`下一步执行者` 与“未提交改动明细”。
- **整改后证据**：

```text
命令：grep -nE "session-id|writer/until|audit-round|audit-baseline|未提交改动明细" HANDOVER.md
输出：5:> session-id：`review-1213/guangeti/lead`｜goal：…
      6:> 下一步执行者：主会话（回执复验/提交协调）｜writer/until：`lead` / `2026-12-13 23:00`
      8:> audit-round：`review-1213`｜audit-baseline：`99518d5`（本轮自审对象 commit；…）
      24:**未提交改动明细**：无；提交后 `git status --short` 为空。
命令：python3 ../yiAgent/scripts/check_handover.py --root /Users/wainshine/newAI --projects guangeti
输出：不合格 0；✅ guangeti
时间：2026-12-13 21:24
```

- **回归测试**：`check_handover` 0 不合格；HANDOVER 五段齐全。
- **关联变更**：CHANGELOG 第 35 行；文档地图第 6 行日期刷新。

### A-03（AGENTS 当前计划自相矛盾、缺 HANDOVER 必读）

- **原问题与证据**：第 113 行写“当前计划见 `docs/PLAN-v1.5.md`”，第 151 行又写“历史计划 `docs/PLAN-v1.5.md`（已完成 M0–M3）”；顶部“先读这三个文件”只列 PROJECT_STATE/EXPERIMENTS/DATA，未指向治理要求的 HANDOVER。
- **整改后证据**：

```text
命令：grep -n "HANDOVER.md\|当前阶段\|当前计划见" AGENTS.md
输出：5:**接手或会话开工：先读 [`HANDOVER.md`](HANDOVER.md)**…
      114:当前计划见本文件「当前计划」，历史计划见 `docs/PLAN-v1.5.md`（M0–M3 已完成）。
      148:**当前阶段（2026-12-13）**：review-1213 存量项目自审…
时间：2026-12-13 21:24
```

- **回归测试**：`97_check_terms.py` → `TERMS OK`（AGENTS 在扫描范围内）；`check_doc_numbers.py` → OK。
- **关联变更**：CHANGELOG 第 35 行；无契约变化。

### A-04（文档地图未登记 r02/本轮，日期陈旧）

- **原问题与证据**：`docs/README.md` 第 27 行只登记 `audit/r01`；`audit/r02/AUDIT-RECEIPT.md` 自 2026-12-01 已存在但未入图；第 6 行 AGENTS 日期仍为 2026-11-15（实际最后提交 2026-11-30）；`PROMPT-SHIJI`/`PROMPT-YONGLE` 未登记。
- **整改后证据**：

```text
命令：grep -n "r02\|review-1213\|PROMPT-SHIJI\|2026-12-13" docs/README.md
输出：58/62 行日期 2026-12-13；84: W2 扫描回执；85: review-1213 自审回执；89: 会话交接提示词
命令：python3 ../yiAgent/scripts/check_links.py --root .
输出：活文档断链 0；42 处均在 release*/work-c 归档快照（历史发布物，不改写）
时间：2026-12-13 21:26
```

- **回归测试**：`check_links` 活文档 0；`check_claims` 0 错误。
- **关联变更**：CHANGELOG 第 35 行；无契约变化。

### A-05（文档 claim 指向不存在的路径）

- **原问题与证据**：`check_claims` 整改前 `错误 2`：`docs/DATA.md:131` 称 `docs/DATA-B/C.md`，磁盘无此文件；`docs/EXPERIMENTS-B.md:804` 称 `docs/RELEASE-v1.2.0-B.md`，全仓无此文件（v1.2.0 数字并入 `docs/releases/RELEASE-v1.2.1-B.md`）。
- **整改后证据**：

```text
命令：python3 ../yiAgent/scripts/check_claims.py --root .
输出：check_claims 1.0.0｜错误 0｜警告 0；✅ 可机器判定的声明与磁盘一致
时间：2026-12-13 21:24
```

- **回归测试**：`check_claims` 0/0；`check_links` 未新增断链。
- **关联变更**：CHANGELOG 第 44 行；无契约变化。

### A-06（README 把历史计划写成“下一步”）

- **原问题与证据**：README 第 118 行把 `docs/PLAN-v1.5.md` 标为“想知道下一步的人 / M0–M4 与决策点”；AGENTS 与文档地图均把该计划定为历史（M0–M3 已完成）。
- **整改后证据**：

```text
命令：grep -n "PLAN-v1.5" README.md
输出：118:| … | 考古的人 | **歷史**：…（M0–M3 已完成）；當前計劃見 [AGENTS.md](AGENTS.md)「當前計劃」 |
      154:…（重訓見 `docs/PLAN-v1.5.md`）…（保留为历史方法指针）
时间：2026-12-13 21:24
```

- **回归测试**：`97_check_terms.py` → `TERMS OK`；README 仍 9 个二级章节。
- **关联变更**：CHANGELOG 第 35 行；无契约变化。

### A-07（CHANGELOG 未登记 r02 与本轮）

- **原问题与证据**：`[未发布]` 只有 W1 回执条目，无 `audit/r02`、无 review-1213；与本轮新增文件不一致（DOC-05）。
- **整改后证据**：

```text
命令：grep -n "r02\|review-1213" CHANGELOG.md
输出：20:新增 audit/r02/AUDIT-RECEIPT.md（W2 回执补记…）
      21:新增 audit/review-1213/AUDIT-RECEIPT.md（review-1213…）
      35:…对齐 review-1213 轮次与当前计划…
      44/45:修正文档 claim 与门禁哈希基准
时间：2026-12-13 21:24
```

- **回归测试**：`check.sh` 的 `DOC NUMBERS OK` 与 `TERMS OK` 通过。
- **关联变更**：无契约变化。

### A-08（文档数字门禁的 zip 哈希基准过期）

- **原问题与证据**：`audit/tools/check_doc_numbers.py` 的 `HASH_KEYS` 把 `14483141…` 标为 `A zip/release-a.json`、`2537de50…` 标为 `B zip/release-b.json`；实际 `data/release-a.json` 为 `ef81446e…`（v1.7.3），`data/release-b.json` 为 `fce919e2…`（v1.2.5），旧值分别是 v1.7.2/v1.2.4。结果是对当前 zip 前缀的“截断哈希”漏检，而门禁仍打印 OK。
- **整改后证据**：

```text
命令：grep -n "A zip\|B zip\|C zip" audit/tools/check_doc_numbers.py
输出：122: "A zip": (vals["A.zip_sha"], "release-a.json"),
      123: "B zip": (vals["B.zip_sha"], "release-b.json"),
      124: "C zip": (vals["C.zip_sha"], "release-c.json"),
命令：python3 - <<'PY'
import json
for k in 'abc':
    d=json.load(open(f'data/release-{k}.json'))
    print(k, (d.get('zip_sha256') or d['artifacts']['zip_sha256'])[:8])
PY
输出：a ef81446e / b fce919e2 / c 613e3433（与派生值一致）
命令：bash scripts/check.sh
输出：9 tests OK + TERMS OK + DOC NUMBERS OK + GATE OK
时间：2026-12-13 21:24
```

- **回归测试**：`check.sh` exit 0；`py_compile` 通过。
- **关联变更**：CHANGELOG 第 45 行；无契约变化。

### A-09（未提交 → 已按业主授权与 GIT-14 提交）

- **原问题与证据**（提交前）：`git status --short` 显示 8 个已跟踪文件修改 + 新增 `audit/review-1213/`；`project_selfcheck` 的 `dirty=true`，`audit_projects` 记 P3=1（GIT-04）；回执无法满足 AUD-27“回执最后=HEAD、tree clean”。
- **业主澄清**：2026-12-13 会话原话“我只禁止pull啊，又没禁止git”——只禁止 `pull`/`push`，不禁止本地 commit。据此按 GIT-14 提交。
- **整改后证据**：

```text
命令：git status --short
输出：（空）
命令：git show -s --format='%h %an <%ae>%n%s%n%b' 58c4398
输出：58c4398 yiAgent <yiAgent@local>
      docs(audit): review-1213 自审回执与文档收口
      …问题ID: A-01～A-10…
      AI-Harness: DSH
      AI-Model: deepseek-flash
时间：2026-12-13 22:56
```

- **回归测试**：`bash scripts/check.sh` exit 0；`project_selfcheck` `dirty=false`（仍因 `.env` FAIL，与提交无关）；未 push。
- **关联变更**：HANDOVER §1 改为“未提交改动：无”；CHANGELOG 已登记。

### A-10（AGENTS git 规则与业主意图不一致，P2/D10）

- **原问题与证据**：`AGENTS.md` 硬约束原写“**不要执行任何 git 写操作**（add/commit/reset/checkout）”，把业主“只禁 pull/push”的意图扩大成全部 git 写操作，导致 A-09 的交付无法闭环。
- **整改后证据**：

```text
命令：grep -n "git 操作" AGENTS.md；grep -n "git" audit/OPERATING.md
输出：AGENTS 13:- **git 操作**：禁止 `pull`/`push`/`reset`/`checkout`/改历史；授权整改/编码会话可本地 `add`/`commit`，
      AGENTS 14:  作者 `yiAgent`，body 带问题ID与 `AI-Harness`/`AI-Model` trailer（GIT-14），不 push、不切分支。
      AGENTS 15:  **不要求 GitHub CLI，GitHub Desktop 可用；pull 不是 commit 前置。** 仓库由用户本人管理。
      OPERATING 20: … git 提交按 GIT-14（业主授权时可本地 commit，否则由所有者执行）。
      OPERATING 23–24: - 不做 `git pull`/`push`/`reset`/`checkout`/改历史；… 不要求 GitHub CLI（GitHub Desktop 可用），pull 不是 commit 前置；
      OPERATING 45: | 主会话 | … 不可写 … `pull`/`push`/重写历史（本地 commit 按 GIT-14） |
时间：2026-12-14 03:15
```

- **回归测试**：按新规则提交成功，commit-msg/pre-commit 钩子通过；`git show -s --format='%an%n%B' 58c4398` 作者 `yiAgent`、trailer 齐全（GIT-14）。
- **关联变更**：CHANGELOG 第 46 行；HANDOVER §3.2 新增“按 AGENTS 误判不能提交”坑。

### A-11（`.gitignore` 缺通用模型/权重兜底，P2/D5）

- **原问题与证据**：`.gitignore` 只有 `data/models/` 与 `work*/`，`models/`、`weights/`、`*.pt`/`*.pth`/`*.ckpt`/`*.onnx`/`*.safetensors`/`*.npz`/`*.pkl`/`*.log` 均未覆盖；`git check-ignore -v models/`、`git check-ignore -v a.pt` 均为 NOT-IGNORED。当前 `git ls-files` 无这些二进制（0 条），尚无实际入库。
- **整改后证据**：

```text
命令：git check-ignore -v models/ weights/ a.pt b.pth c.ckpt d.onnx e.safetensors f.npy g.npz h.pkl i.pickle j.log
输出：models/ .gitignore:40:models/；weights/ .gitignore:41:weights/；
      a.pt .gitignore:42:*.pt；…；j.log .gitignore:51:*.log（12 类全部命中）
命令：git ls-files -ci --exclude-standard | wc -l
输出：0
时间：2026-12-14 03:16
```

- **回归测试**：`bash scripts/check.sh` → GATE OK；`git status --short` 仅本轮文档/配置改动。
- **关联变更**：CHANGELOG 新增 A-11 条目；无契约变化。

### A-12（Git 规则缺 D-032 三项口径，P2/D10）

- **原问题与证据**：AGENTS/OPERATING 的 git 规则虽已允许本地 commit，但未写“不要求 GitHub CLI、GitHub Desktop 可用、pull 不是 commit 前置”；接手者仍可能因无法 pull/无 CLI 拒绝提交。
- **整改后证据**：

```text
命令：grep -n "GitHub Desktop\|pull 不是" AGENTS.md audit/OPERATING.md
输出：AGENTS.md:15:  **不要求 GitHub CLI，GitHub Desktop 可用；pull 不是 commit 前置。**
      audit/OPERATING.md:24:  不要求 GitHub CLI（GitHub Desktop 可用），pull 不是 commit 前置；
命令：grep -rn "必须 pull" AGENTS.md audit/OPERATING.md README.md
输出：（无命中）
时间：2026-12-14 03:16
```

- **回归测试**：`check.sh` GATE OK；`check_handover` 不合格 0；本地 commit 仍按 GIT-14 执行。
- **关联变更**：CHANGELOG 新增 A-12 条目。

### A-13（历史 tag 全 lightweight，P2/D8，待业主决策）

- **原问题与证据**：20 个 tag（`v1.1.0`–`v1.7.3`）全部是 lightweight：`objecttype=commit`、无 tagger、无 annotated/signed；命名是旧式 `vX.Y.Z`，不是多产品线要求的 `<product>-vX.Y.Z`；`git tag --points-at HEAD` 为空。VER-12 要求 annotated，VER-14 规定已发布 tag 不可移动/删除/覆盖。
- **只读核对**：

```text
命令：git for-each-ref refs/tags --format='%(refname:short)|%(objecttype)|%(objectname:short)|%(creatordate:short)'
输出：20 行均为 |commit|…；无 tagger/annotated
命令：git for-each-ref refs/tags --format='%(objecttype)' | sort | uniq -c
输出：20 commit
命令：git tag --points-at HEAD
输出：（空）
命令：python3 ../yiAgent/scripts/check_release.py --repo /Users/wainshine/newAI/guangeti
输出：阻断 1｜警告 1；tag v1.7.3 不是 annotated tag（VER-12）；
      缺发布说明目录 docs/releases/v1.7.3/（REL-01）；tag v1.7.3 不在 HEAD（REL-01）
时间：2026-12-14 03:16
```

- **整改后证据**：未改 tag、未移动、未删除、未重打；按 VER-14 交业主决策。
- **决策请求（需业主书面选择）**：
  1. **保持现状**（推荐）：历史 20 个 lightweight 作为历史例外保留；从下一个版本起按 VER-12 annotated + `<product>-vX.Y.Z`，在 HANDOVER/CHANGELOG 登记例外。
  2. **补记 annotated**：业主指定版本与 commit，对已发布版本另打 annotated tag（旧 tag 保留，不改历史）；需业主批准。
  3. **规则豁免**：若认定 lightweight 可接受，由治理侧修订 VER-12 并登记例外；本仓不单方面改治理规则。
- **关联变更**：HANDOVER 待办新增 tag 决策项；本轮不改 `docs/releases/`（缺 `v1.7.3/` 属发布流程范围外观察）。

## 4. 未闭环与豁免

| 问题ID | 状态 | 卡点 | 计划完成 | 申请豁免？ |
|---|---|---|---|---|
| A-01 | 未整改（待业主） | `.env` 真实 key；影响面已核（未跟踪/无历史/ignore/0600）；需业主书面批准后轮换/删除，本仓不读取/不删除/不改文件 | 业主书面批准后 | 否；P0 不豁免 |
| A-13 | 未整改（待业主决策） | 20 个历史 tag 全 lightweight、旧命名；按 VER-14 不移动/删除；补记 annotated 或登记例外均需业主决定 | 业主书面选择后 | 否；决策项 |

> A-02～A-12 均已闭环；A-01 是 W2 `W2-SEC-01` 的延续，不是本轮新引入；A-13 为历史 tag 决策项，本轮未动 tag。本轮未新增任何凭据/隐私数据。自审不替代 L2，结论以治理侧复验为准。

## 5. 残留风险与说明

- **提交**：整改提交 `58c4398`；2026-12-14 复核提交 `d6fe1d4`，作者 `yiAgent`、body 带问题ID与 `AI-Harness`/`AI-Model` trailer（GIT-14），未 push、未切分支；回填提交见 HEAD（`git log -1`）。
- **回填说明**：`58c4398` 为 2026-12-13 整改提交；`d6fe1d4` 为 2026-12-14 复核提交；回填提交按 GIT-12/GIT-14 收口。
- **`.env` 非误报**：未使用 `--exclude`；影响面为“本地 0600、未跟踪、无历史、被 ignore”，无证据表明已外泄；轮换/删除需业主书面批准。`check_secrets` 扫了 496 个文本文件（跳过 19,504 个二进制/超大/非文本），另有 10 个 >1 MB 文本文件未扫，属工具已知盲区。
- **D-031 证据**：`audit_evidence_dir` exit 0；无 `evidence/` 目录；本轮只写单一 `AUDIT-RECEIPT.md`，未拆小文件、未生成 SHA256SUMS 清单。
- **历史 tag**：20 个 lightweight、旧命名、均不在 HEAD；未移动/删除/重打；决策请求见 A-13。`check_release` 另报 `docs/releases/v1.7.3/` 缺失，属发布流程范围外观察，不在本轮补建。
- **`.gitignore`**：已补 `models/`、`weights/` 与二进制权重/日志兜底；当前 tracked-but-ignored 0，未发现已入库的模型/权重文件。
- **断链**：`check_links` 的 42 处均在 `release*/README.md` 与 `work-c/*_backup/` 发布快照，属归档物相对链接，未改写；根/`docs` 活文档 0 断链。
- **历史引用**：`docs/releases/RELEASE-v1.6.4.md:53` 仍引用不存在的 `docs/RELEASE-v1.2.0-B.md`；按“历史发布说明只追加不改写”未动，实际 v1.2.0 数字见 `docs/releases/RELEASE-v1.2.1-B.md`。
- **环境差异**：本机 Python 3.14；`13_qa`/`check.sh` 的写盘口径已验证只落 `/tmp` 或 `work/` 既有只读检查路径；未重建字体、未改制品哈希。
- **范围外发现**：registry 的 `health: warn`/`last_commit` 由治理仓维护，本轮只读；其刷新留待回执复验后由治理侧处理。
- **审计隔离**：本会话为自审方，不给自己签字；未改 `yiAgent`、未改他人报告、未 push/tag。未启用子智能体。

## 6. 验收记录

**自检输出摘要**（`project_selfcheck.py --project guangeti --history --run-tests --json`，head `0c34893`，dirty=false，2026-12-14 03:24）：

```text
result=FAIL（head=0c34893 dirty=false）
audit_projects   exit=0  issues=0 P0=0 P1=0 P2=0
audit_evidence_dir exit=0  无 evidence/ 目录
check_handover   exit=0  ✅ guangeti
check_drift      exit=0  ✅ 未发现文档漂移
check_secrets    exit=1  3 项风险（critical=1, high=1, medium=1；均为 .env）
check_test_gate  exit=0  — guangeti: bash scripts/check.sh → exit 0（Ran 9 tests in 0.007s /  / OK）
```

> `audit_projects` 的 `issues=0` 表示工作区 clean；`audit_evidence_dir` exit 0 表示 D-031 合规；`result=FAIL` 仍只因 `.env`（A-01）。

| 复验项 | 做法 | 结果 |
|---|---|---|
| 抽查 A-02 | `check_handover.py --projects guangeti`；`grep` HANDOVER 字段 | 通过（不合格 0；session-id/writer/audit-round/audit-baseline 在第 5/6/8 行） |
| 抽查 A-03/A-06 | `grep` AGENTS/README；`97_check_terms.py` | 通过（指针与历史定位一致；`TERMS OK`） |
| 抽查 A-04 | `check_links.py --root .` | 通过（活文档 0；42 处归档快照） |
| 抽查 A-05 | `check_claims.py --root .` | 通过（错误 0、警告 0） |
| 抽查 A-08 | `bash scripts/check.sh`；`py_compile` | 通过（`DOC NUMBERS OK`、`GATE OK`、exit 0） |
| 抽查 A-11 | `git check-ignore -v models/ … j.log`；`git ls-files -ci --exclude-standard` | 通过（12 类命中；tracked-but-ignored 0） |
| 抽查 A-12 | `grep -n "GitHub Desktop\|pull 不是" AGENTS.md audit/OPERATING.md` | 通过（两文件均命中；无“必须 pull”） |
| A-13 tag 复核 | `git for-each-ref`；`check_release.py --repo …` | 未闭环（20 lightweight/0 annotated/0 在 HEAD；待业主决策，未改 tag） |
| D-031 证据 | `project_selfcheck --history --run-tests` 的 `audit_evidence_dir` | 通过（无 `evidence/` 目录；回执单文件） |
| 跨仓边界 | `check_boundary.py --projects guangeti` | 通过（违规 0） |
| 制品/三线 | `83_verify_ab_c.py`；`31 --check-release`；`shasum -c release*/SHA256SUMS` | 通过（`A/B INTACT`；`RELEASE CKPT OK`；A/B/C 全 OK） |
| 字体 QA | `13_qa.py --font build/GuanGeKai-Regular.ttf --real build/GuanGeKai-Real.ttf` | 通过（`20992/20992`；real-subset `2261/2261`；outline match OK） |
| 提交状态 | `git status --short`；`git log -1 --format='%an%n%B'` | 空；作者 `yiAgent`；trailer 齐全（A-09/A-10/A-11/A-12） |
| 是否引入新问题 | `audit_projects.py --projects guangeti --no-write` | 无问题（P0/P1/P2/P3=0） |
| 测试门禁实跑 | `check_test_gate.py --projects guangeti --run` | 通过（exit 0；`check.sh` 9 tests + TERMS + DOC NUMBERS） |

- 复验人：治理侧/审计会话（待指派；本会话为自审方，不代签）｜复验日期：待定｜结论：**部分未通过**（A-01 P0、A-13 待业主决策；其余已验）
- 签字：不需要人工 md 签字；验收结论以治理仓 `reports/CURRENT.md` 与审计台账为准（AUD-27）。
