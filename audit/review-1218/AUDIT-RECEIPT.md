# guangeti 审计回执 — 2026-12-18

> 回执ID：`RCPT-GGT-20261218-01`｜对应报告ID：`none`（业务仓自服务自审 L1，无治理侧 AUD 报告；**自审不替代 L2**）
> 审计轮次：`review-1218`｜整改执行：`lead`（DSH 项目主会话，自审→自修→自验；未启用子智能体）｜回执提交：`2026-12-18`｜复验状态：**待复验**（自审不替代 L2；A-01 P0 与 A-13 决策待业主）
> 整改基线：`audit-baseline: cd54ac6`（本轮自审对象 commit；上一轮回执 [audit/review-1214/AUDIT-RECEIPT.md](../review-1214/AUDIT-RECEIPT.md)）｜整改提交：`@@COMMIT@@`；回执回填提交见 `git log -1`
> 自检：`GOV_PATH=/Users/wainshine/newAI/yiAgent; python3 "$GOV_PATH/scripts/project_selfcheck.py" --project guangeti --repo "$PWD" --json` → `result=FAIL`（仅 `check_secrets`，`.env`，继承 P0）；`audit_evidence_dir` exit 0；`dirty=false`（摘要见 §6）
> 关联：[AGENTS](../../AGENTS.md)、[HANDOVER](../../HANDOVER.md)、[CONTRACTS](../../CONTRACTS.md)、[CHANGELOG](../../CHANGELOG.md)、[上一轮回执](../review-1214/AUDIT-RECEIPT.md)

## 0. 范围与方法

- **本机与路径**：`python3 scripts/machine_profile.py` → machine=newAI、root=/Users/wainshine/newAI、repo=/Users/wainshine/newAI/yiAgent；只使用 `/Users/wainshine/newAI/yiAgent`，未读另一台机器的路径。
- **开工基线（2026-12-18 19:27 CST，写入前）**：本仓 `/Users/wainshine/newAI/guangeti`，分支 `main`，HEAD `cd54ac610be6accd92c9cff2787f72b6256dbb62`，`git status --short` 为空 → **基线清单为空**；治理仓 `/Users/wainshine/newAI/yiAgent`，分支 `main`，HEAD `db200e5a3f1a4b0c738a2a85bb9a83bc39889111`，`git status --short` 为空（只读，未改）。
- **必读**：本仓 `AGENTS.md`、`HANDOVER.md`（另按需查 `README.md`、`CHANGELOG.md`、`docs/README.md`、`audit/OPERATING.md`、`audit/facts/CHANGELOG.md`）；治理仓 `AGENTS.md`、`docs/QUICKSTART.md`、`docs/05-审计规范.md`、`docs/14-项目注册与接入.md` §14.3.1/§14.4、`templates/AUDIT-RECEIPT.template.md`、`templates/HANDOVER.template.md`；按需查 `docs/04` GIT-08/GIT-12/GIT-14、SEC-01/SEC-06、`docs/07` 与 `registry/projects.yaml`。
- **注册/监控**：`registry/projects.yaml` 有 `guangeti`（T1、A0、`health: warn`）；本轮只读，未改 registry、未改治理仓。
- **对象**：开工 HEAD `cd54ac6`（clean，dirty=false）即本轮自审对象；本轮整改仅文档与 `audit/review-1218/` 回执，按 GIT-14 本地提交（不 push/pull/reset/checkout/改历史）；`audit/r01`、`audit/r02`、`audit/review-1213`、`audit/review-1214` 历史回执不覆盖。
- **边界**：未改 `build/`、`release*/`、`data/`、`scripts/`、`tests/`、字体/zip/校验和；未改 `yiAgent` 与其他项目；未动 tag；`.env` 未改、未删除，只提取变量名（不输出值）；按 D-031 证据内嵌本回执，未新建 `evidence/` 目录（`audit_evidence_dir` exit 0）。
- **方法**：baseline 与整改后均跑 `project_selfcheck.py --project guangeti --repo "$PWD" --json`（按提示词原命令）及 `--history --run-tests --json`；另跑 `audit_projects.py --no-write`、`check_handover`/`check_drift`/`check_claims`/`check_links`/`check_boundary`/`check_release`、`bash scripts/check.sh`、`13_qa`/`83`/`31 --check-release`、`shasum -a 256 -c release*/SHA256SUMS`、`git grep`/`git log` 只读对账。
- **覆盖维度**：D1 文档/交接（R18-01～R18-05、R18-07）；D2 规格/需求（沿用 `project.md` G-1～G-4，无新增）；D3 代码质量（未改代码；R14-08 句柄警告结转）；D4 测试门禁（9 用例 + `check.sh`）；D5 数据/产物（`13_qa`/`83`/`31`/`SHA256SUMS`）；D6 契约/跨仓边界（`check_boundary --all` 新增 0）；D7 隐私与安全（`check_secrets`，`.env` P0 结转；R18-06）；D8 版本/变更（`VERSION*`、CHANGELOG）；D9 资源/并发（未跑重负载）；D10 可维护性/交接（HANDOVER、文档地图、facts CHANGELOG）。

## 1. 整改总览

| 项 | 数量 | 说明 |
|---|---|---|
| 本轮新增问题总数 | 7 | `R18-01`～`R18-07`（无治理报告，编号本轮自建；P0=0、P1=0、P2=4、P3=3） |
| 已闭环 | 7 | 逐条见第 2/3 节 |
| 部分完成 | 0 | — |
| 未整改 | 0 | 本轮新增项无未整改；结转项见 §4 |
| 申请豁免 | 0 | 无 |

一句话结论：本轮自审新增 7 项已全部闭环（`R18-01`～`R18-07`）；另结转 `A-01`（P0，`.env`，待业主）、`A-13`（P2 历史 tag/发布说明决策，待业主）、`R14-08`（P3 句柄警告，待编码轮）。**因 `A-01` P0 未闭环，`project_selfcheck` 仍为 FAIL，不满足进入下一轮独立审计的 L1 前提**；自审不替代 L2。

## 2. 问题闭环明细

> 一条问题一行，问题ID 与本节/§3 一致；新编号从 `R18-01` 起，未改历史编号。

| 问题ID | 等级 | 整改动作（改了什么） | 修改文件 | commit | 复现/验证命令 | 实际结果 | 自检结论 |
|---|---|---|---|---|---|---|---|
| R18-01 | P2（D1/D10） | HANDOVER 更新者/session-id/audit-round/audit-baseline/验证/待办/下一步均停 review-1214；刷新为 review-1218、`audit-baseline: cd54ac6`、验证表 2026-12-18、回执链接；最近完成的事由 6 条收为 5 条 | `HANDOVER.md` | `@@COMMIT@@` | `grep -nE "session-id\|audit-round\|audit-baseline\|review-1218 回执复验" HANDOVER.md`；`python3 ../yiAgent/scripts/check_handover.py --root /Users/wainshine/newAI --projects guangeti` | 第 5/8/42 行命中 review-1218；`不合格 0`，exit 0 | 已闭环 |
| R18-02 | P2（D1） | AGENTS「当前计划」仍写 review-1214，且历史回执清单漏 review-1214；改为 2026-12-18 / review-1218，并补 review-1214 历史回执指针 | `AGENTS.md` | `@@COMMIT@@` | `grep -nE "当前阶段\|本轮回执" AGENTS.md`；`python3 ../yiAgent/scripts/check_claims.py --root .` | 第 152–153 行命中 review-1218 与 review-1214 历史；`错误 0｜警告 0` | 已闭环 |
| R18-03 | P2（D1） | 文档地图未登记 review-1218、review-1214 回执仍标“生效”、HANDOVER/CHANGELOG/AGENTS/README 的“最后更新”未刷 2026-12-18；补第 36 行、review-1214 改历史、日期刷新 | `docs/README.md` | `@@COMMIT@@` | `grep -nE "review-1214 自审回执\|review-1218 自审回执\|^\| 1 \| 交接\|^\| 6 \| 交接\|^\| 30 \| 项目" docs/README.md`；`python3 ../yiAgent/scripts/check_links.py --root .` | 第 57/62/86/91/92 行命中；活文档断链 0（42 处为归档快照） | 已闭环 |
| R18-04 | P3（D1） | 根 `README.md`「測試與門禁」仍标 review-1214；改为 review-1218，测试/门禁声明与实际一致（9 用例、5 条已知 ResourceWarning 未变） | `README.md` | `@@COMMIT@@` | `grep -n "review-1218" README.md`；`bash scripts/check.sh` | 第 164 行命中；`GATE OK`，exit 0 | 已闭环 |
| R18-05 | P3（D8） | CHANGELOG `[未发布]` 未记录 review-1218；在新增/变更/修复各补一条 | `CHANGELOG.md` | `@@COMMIT@@` | `grep -n "review-1218" CHANGELOG.md` | 第 23/39/55 行命中 | 已闭环 |
| R18-06 | P2（D7） | HANDOVER「环境状态」未按 SEC-06 列 `.env` 文件名/环境变量名/轮换日期；补 `.env`（gitignored、0600、mtime 2026-10-30）、变量名 `VISION_API_KEY`/`VISION_BASE_URL`/`VISION_MODEL`（不记值）、90 天约至 2027-01-28 待业主确认；不声称已轮换 | `HANDOVER.md` | `@@COMMIT@@` | `grep -n "环境状态" HANDOVER.md`；`git check-ignore -v .env`；`stat -f '%Sp %z %Sm' .env` | 第 22 行含 3 个变量名与期限；`.gitignore:61:.env`；`-rw------- 120 Oct 30 12:17:19 2026` | 已闭环 |
| R18-07 | P3（D1） | `audit/facts/CHANGELOG.md` 未记 review-1218 台账变更；追加 2026-12-18 条目（复核/文档同步/未改制品/回执指针） | `audit/facts/CHANGELOG.md` | `@@COMMIT@@` | `grep -n "review-1218" audit/facts/CHANGELOG.md` | 第 539/542/544 行命中 | 已闭环 |

**填写规则说明**：`修改文件` 只列实际改动；`commit` 为本轮整改提交 `@@COMMIT@@`（回执回填提交见 `git log -1`）；`复现/验证命令` 均在仓库根或治理仓根可独立运行；结转项见 §4。

## 3. 逐条证据

### R18-01（HANDOVER 轮次/基线仍停 review-1214，P2/D1）

- **原问题与证据**（开工 `cd54ac6`）：`HANDOVER.md` 第 4/5/8/9 行仍是 `review-1214`、`audit-baseline: fcbe9c4`、`本轮回执` 指向 `audit/review-1214/AUDIT-RECEIPT.md`；验证/待办/下一步均停留在 2026-12-14。
- **整改后证据**：

```text
命令：grep -nE "session-id|audit-round|audit-baseline|review-1218 回执复验" HANDOVER.md
输出：5:> session-id：`review-1218/guangeti/lead`｜goal：完成 review-1218 自审→自修→自验，落 `audit/review-1218/AUDIT-RECEIPT.md`
      8:> audit-round：`review-1218`｜audit-baseline：`cd54ac6`（本轮自审对象 commit；…）
      42:| P1 | review-1218 回执复验 | 交治理侧只读抽检（回执已提交，见 HEAD） | `audit/review-1218/AUDIT-RECEIPT.md` 落盘且复跑证据一致 | 治理侧复验 |
命令：python3 ../yiAgent/scripts/check_handover.py --root /Users/wainshine/newAI --projects guangeti
输出：check_handover 1.0.0｜项目 1｜外围豁免 0｜不合格 0；✅ guangeti
时间：2026-12-18 19:38
```

- **回归测试**：`bash scripts/check.sh` exit 0（9 tests OK + TERMS OK + DOC NUMBERS OK + GATE OK）；`check_claims` 错误 0。
- **关联变更**：CHANGELOG 第 39/55 行；无契约变化。

### R18-02（AGENTS 当前计划仍写 review-1214，P2/D1）

- **原问题与证据**（开工 `cd54ac6`）：`AGENTS.md` 第 152 行“当前阶段（2026-12-14）：review-1214…”；第 153 行历史清单只列到 review-1213。
- **整改后证据**：

```text
命令：grep -nE "当前阶段|本轮回执" AGENTS.md
输出：152:**当前阶段（2026-12-18）**：review-1218 存量项目自审（自检 → 自修 → 自验 → 回执），以及 P0-2/P0-1 的方案决策。
      153:历史 W1 非代码整改、W2 测试门禁收口、review-1213 与 review-1214 自审均已回执（`audit/r01/`、`audit/r02/`、`audit/review-1213/`、`audit/review-1214/`）；本轮回执见 `audit/review-1218/AUDIT-RECEIPT.md`。
命令：python3 ../yiAgent/scripts/check_claims.py --root .
输出：check_claims 1.0.0｜错误 0｜警告 0
时间：2026-12-18 19:38
```

- **回归测试**：`97_check_terms.py` → `TERMS OK`；`check_claims` 0 错误。
- **关联变更**：CHANGELOG 第 39/55 行。

### R18-03（文档地图未登记 review-1218 且 review-1214 仍标生效，P2/D1）

- **原问题与证据**（开工 `cd54ac6`）：`docs/README.md` 第 91 行是 `review-1214 ... 生效`，无 review-1218 行；第 57/58/62/86 行日期仍为 2026-12-14。
- **整改后证据**：

```text
命令：grep -nE "review-1214 自审回执|review-1218 自审回执|^\| 1 \| 交接|^\| 6 \| 交接|^\| 30 \| 项目" docs/README.md
输出：57:| 1 | 交接文档 | `HANDOVER.md` | 生效 | 2026-12-18 | 当前状态、待办、坑、下一步 |
      62:| 6 | 交接规则 | `AGENTS.md` | 生效 | 2026-12-18 | 硬约束、发布流程、常见坑 |
      86:| 30 | 项目 README | `README.md` / `README-B.md` / `README-C.md` | 生效 | 2026-12-18 | 用户入口（含测试/门禁声明） |
      91:| 35 | review-1214 自审回执 | `audit/review-1214/AUDIT-RECEIPT.md` | 历史 | 2026-12-14 | 上一轮自审（不替代 L2） |
      92:| 36 | review-1218 自审回执 | `audit/review-1218/AUDIT-RECEIPT.md` | 生效 | 2026-12-18 | 本轮自审（不替代 L2） |
命令：python3 ../yiAgent/scripts/check_links.py --root .
输出：❌ 发现 42 处问题（missing-target=42）——均为 release*/ 与 work-c/*_backup/ 归档快照；活文档断链 0
时间：2026-12-18 19:38
```

- **回归测试**：`check_links` 活文档 0（42 处归档快照不变）；`check_claims` 0 错误；`check_doc_numbers` OK。
- **关联变更**：CHANGELOG 第 55 行。

### R18-04（README 门禁声明仍标 review-1214，P3/D1）

- **原问题与证据**（开工 `cd54ac6`）：`README.md` 第 164 行“本輪 review-1214 自審…”；实际 `scripts/check.sh` 已跑 9 tests。
- **整改后证据**：

```text
命令：grep -n "review-1218" README.md
输出：164:本輪 review-1218 自審：`tests/` 與本地門禁聲明已與實際一致（無新增執行依賴）。
命令：bash scripts/check.sh > /tmp/check-r1218-mid.log 2>&1; echo exit=$?; tail -3 /tmp/check-r1218-mid.log
输出：exit=0；TERMS OK；checked 15 current docs, 2802 lines；DOC NUMBERS OK；GATE OK
时间：2026-12-18 19:38
```

- **回归测试**：`bash scripts/check.sh` exit 0；`Ran 9 tests`（5 条 ResourceWarning 同前，R14-08）。
- **关联变更**：CHANGELOG 第 55 行。

### R18-05（CHANGELOG 未记录 review-1218，P3/D8）

- **原问题与证据**（开工 `cd54ac6`）：`CHANGELOG.md` `[未发布]` 最新条目止于 review-1214。
- **整改后证据**：

```text
命令：grep -n "review-1218" CHANGELOG.md
输出：23:- 新增 `audit/review-1218/AUDIT-RECEIPT.md`（review-1218；影响：本轮自审留痕；验证：回执内命令）
      39:- HANDOVER/AGENTS/文档地图/README 对齐 review-1218 轮次与 `cd54ac6` 基线；HANDOVER 环境状态补 `.env` 变量名与期限（SEC-06；R18-01～R18-06；…）
      55:- 同步 review-1218 文档轮次：docs/README 登记 review-1218 回执并降 review-1214 为历史；…（review-1218 R18-01～R18-07；…）
时间：2026-12-18 19:38
```

- **回归测试**：`bash scripts/check.sh` → `TERMS OK`、`DOC NUMBERS OK`、`GATE OK`（exit 0）。
- **关联变更**：无契约变化。

### R18-06（HANDOVER 环境状态未按 SEC-06 登记凭据文件名/变量名/轮换日期，P2/D7）

- **原问题与证据**（开工 `cd54ac6`）：`HANDOVER.md` 第 22 行“环境状态”只写 Python 依赖、源 PDF、`data/base/`，未写 `.env` 文件名、环境变量名与轮换日期（治理仓 `docs/04` SEC-06 要求 HANDOVER 的“环境与凭据”段只写变量名/文件名/轮换日期、长期凭据 90 天轮换）。
- **整改后证据**：

```text
命令：grep -n "环境状态" HANDOVER.md
输出：22:| 环境状态 | Python 3.14 + fontTools/numpy 可用；源 PDF 与 `data/base/` 字体已就位；不动 `data/vendor/zi2zi-JiT`；本地 `.env`（gitignored，0600，mtime 2026-10-30）已配置 `VISION_API_KEY` / `VISION_BASE_URL` / `VISION_MODEL`（只记变量名，不记值）；轮换日期未见记录（按 90 天约至 2027-01-28，待业主确认） |
命令：git check-ignore -v .env；stat -f '%Sp %z %Sm' .env
输出：.gitignore:61:.env	.env；-rw------- 120 Oct 30 12:17:19 2026
时间：2026-12-18 19:38
```

- **边界说明**：只从 `.env` 提取变量名（3 个），未输出/未记录任何值；未改 `.env`。
- **回归测试**：HANDOVER 五段结构未变；`check_handover` 不合格 0；`check_claims` 0 错误。
- **关联变更**：CHANGELOG 第 39 行；无契约变化。

### R18-07（`audit/facts/CHANGELOG.md` 未记 review-1218 台账变更，P3/D1）

- **原问题与证据**（开工 `cd54ac6`）：`audit/facts/CHANGELOG.md` 最新条目止于 `2026-12-14 20:55 CST — review-1214`。
- **整改后证据**：

```text
命令：grep -n "review-1218" audit/facts/CHANGELOG.md
输出：539:## 2026-12-18 19:40 CST — review-1218：本轮文档同步与回执
      542:- 本轮文档同步：HANDOVER/AGENTS/README/docs/README/CHANGELOG 对齐 review-1218 与 `cd54ac6` 基线；…
      544:- 回执：`audit/review-1218/AUDIT-RECEIPT.md`（新增 R18-01～R18-07 已闭环；A-01 P0、A-13 P2、R14-08 P3 结转）。
时间：2026-12-18 19:38
```

- **回归测试**：`bash scripts/check.sh` → `DOC NUMBERS OK`；未改冻结台账 v13 与制品。
- **关联变更**：CHANGELOG 第 55 行。

## 4. 未闭环与豁免

| 问题ID | 等级 | 状态 | 证据/影响 | 卡点 | 责任人 | 期限 | 计划 | 申请豁免？ |
|---|---|---|---|---|---|---|---|---|
| A-01（review-1213 结转） | P0（安全） | 未整改（待业主） | `check_secrets` 3 项（critical=1/high=1/medium=1，均在 `.env`：OpenAI 风格 key + 无引号赋值 + 凭据文件名）；`project_selfcheck` 因此 exit 1 / result=FAIL。`.env` 未跟踪、无历史、已被 `.gitignore:61` 忽略、0600/120B | 需业主书面决定/轮换；本仓不读取值、不删除、不改文件 | 业主（执行由业主或指定人；执行人待业主指定） | 待业主指定（建议 2026-12-25 前答复；按 mtime 90 天轮换约 2027-01-28） | 业主在外部轮换后删除/移出仓库，或书面风险接受并给出处置；之后复跑 selfcheck；若 `.env` 作为合法本地凭据保留，需治理侧统一 `check_secrets` 豁免口径 | 否；P0 不豁免 |
| A-13（review-1213 结转） | P2（发布/决策） | 未整改（待业主决策） | 20 个历史 tag 全 `objecttype=commit`（lightweight）、旧命名；`check_release` 阻断 1（`tag v1.7.3 不是 annotated tag（VER-12）`、`缺发布说明目录：docs/releases/v1.7.3/（REL-01）`）+ 警告 1（tag 不在 HEAD） | 按 VER-12 不移动/不删除现有 tag；需业主书面选择 A-13 三选项 | 业主 | 待业主指定 | 按 A-13 三个选项处理；下一版 tag 按 `<product>-vX.Y.Z` annotated；补 `docs/releases/v1.7.3/` | 否；决策项 |
| R14-08（review-1214 结转） | P3（D3） | 未整改（范围外） | `bash scripts/check.sh` 9 tests 中 5 条 `ResourceWarning: unclosed file`，来源 `scripts/atomic_jsonl.py:39`（3）与 `tests/test_atomic_jsonl.py:22/43`（2）；exit 0 | 改 `scripts/` 触发 OPERATING §5 基线漂移，需建 v14；主会话不写脚本，属编码轮 | 编码轮 / A 线 | 待编码轮排期（未指定） | 编码轮用上下文管理器收口并建 v14 快照；已在 HANDOVER 待办 | 否；P3 范围外 |

> 本轮没有申请豁免。`A-01` 为 W2 `W2-SEC-01` 的延续；`A-13` 为历史 tag 决策项；`R14-08` 为上轮 P3 范围外。本轮未新增凭据/隐私数据，未为让门禁通过而使用 `--exclude`。另：HANDOVER 待办中 X-11/X-12/X-13 等 W1 P0 决策项属历史产品/发布批次遗留，不在本回执新增问题编号内，仍待业主，未在本轮动制品。

## 5. 残留风险与说明

- **`.env` 非误报**：只核对元数据：`git ls-files -- .env` 空、`git log --all -- .env` 空、`git check-ignore -v .env` → `.gitignore:61:.env`、`stat -f '%Sp %z %Sm' .env` → `-rw------- 120 Oct 30 12:17:19 2026`；本轮只提取变量名 `VISION_API_KEY`/`VISION_BASE_URL`/`VISION_MODEL`，未读取/未打印/未提交/未删除/未修改值；未使用 `--exclude`。`check_secrets` 3 项风险均同源 `.env`（critical=1/high=1/medium=1）。
- **`check_secrets` 扫描完整性**：本轮 JSON 报 `files_scanned=499`、`files_skipped=19501`、`files_skipped_large=10`、`partial=true`（达到 `--max-files=20000` 上限）；这是工具/大仓限制，属已知盲区，未作为“零风险”的依据；`check_test_gate` 等不受影响。
- **提交**：整改提交 `@@COMMIT@@`；回执回填提交见 `git log -1`；作者/committer 为 `yiAgent <yiAgent@local>`、body 带问题ID与 `AI-Harness`/`AI-Model` trailer（GIT-14）；未 push/pull、未切分支、未改历史；`git status --short` 在提交后为空（基线清单为空）。
- **D-031 证据**：`audit_evidence_dir` exit 0（无 `evidence/` 目录）；本轮只写单一 `audit/review-1218/AUDIT-RECEIPT.md`，未拆小文件、未生成 SHA256SUMS 清单。
- **历史 tag**：20 个 tag 全部 lightweight（`git for-each-ref refs/tags --format='%(objecttype)' | sort | uniq -c` → `20 commit`）；未移动/删除/重打；`check_release` 阻断见 §4 A-13。`docs/releases/v1.7.3/` 缺失未补建（发布流程范围外，与 A-13 同批由业主决定）。
- **断链**：`check_links` 42 处均在 `release*/README.md` 与 `work-c/*_backup/` 历史归档快照；根/`docs`/`audit` 活文档 0 断链。本轮新增链接均可达。
- **范围外发现**：治理仓 `registry/projects.yaml` 的 `guangeti.last_commit` 仍为 `2026-12-13`（本仓 HEAD 已含 2026-12-14/12-18 提交）；registry 由治理侧维护，本轮只读未改，留待治理侧刷新。`health: warn` 也由治理侧在复验后决定。
- **环境差异**：本机 Python 3.14；`13_qa` 输出到 `/tmp/qa-r1218`，`check.sh` 只读运行；未重建字体、未改制品哈希；`31 --check-release` 与 `release*/SHA256SUMS` 原样通过。
- **未启用子智能体**；自审方不给自己签字，未改 `yiAgent`、未改他人报告、未 push/tag。**自审不替代 L2**。

## 6. 验收记录

**基线自检输出摘要**（2026-12-18 19:29，head `cd54ac6`，dirty=false，`GOV_PATH=/Users/wainshine/newAI/yiAgent python3 "$GOV_PATH/scripts/project_selfcheck.py" --project guangeti --repo "$PWD" --json`，exit 1）：

```text
result=FAIL（head=cd54ac6 dirty=false）
audit_projects      exit=0  issues=0 P0=0 P1=0 P2=0
audit_evidence_dir  exit=0  无 evidence/ 目录
check_handover      exit=0  ✅ guangeti
check_drift         exit=0  ✅ 未发现文档漂移
check_secrets       exit=1  check_secrets: 3 项风险（medium=1, critical=1, high=1）
check_test_gate     exit=0  — guangeti: bash scripts/check.sh（未执行，--run 可验证）

# 同命令加 --history --run-tests（19:30，exit 1）：
check_test_gate     exit=0  — guangeti: bash scripts/check.sh → exit 0（Ran 9 tests in 0.008s / OK）
其余 gate 同上（check_secrets exit=1 不变）
```

**整改后复跑**（head `@@COMMIT@@`，dirty=false，`--json` 与 `--history --run-tests --json` 均复跑；摘要）：

```text
result=FAIL（head=@@COMMIT@@ dirty=false）
audit_projects      exit=0  issues=0 P0=0 P1=0 P2=0
audit_evidence_dir  exit=0  无 evidence/ 目录
check_handover      exit=0  ✅ guangeti
check_drift         exit=0  ✅ 未发现文档漂移
check_secrets       exit=1  check_secrets: 3 项风险（medium=1, critical=1, high=1）  ← .env 遗留 P0
check_test_gate     exit=0  — guangeti: bash scripts/check.sh → exit 0（Ran 9 tests / OK）
（--run-tests 时 exit 0；无 --run-tests 时 check_test_gate 仅核对来源）
```

**项目门禁与制品复核（2026-12-18，修复后）**：

```text
$ bash scripts/check.sh        → exit 0：Ran 9 tests / OK；TERMS OK；DOC NUMBERS OK；GATE OK（5 条 ResourceWarning，同 R14-08）
$ python3 scripts/13_qa.py --font build/GuanGeKai-Regular.ttf --real build/GuanGeKai-Real.ttf --work work --outdir /tmp/qa-r1218
  → coverage 20992/20992 = 100.0000%；empty 0 tiny 0 huge 0；real-subset glyphs 2261 cmap 2261 -> OK；outline match 2261/2261 -> OK（exit 0）
$ python3 scripts/83_verify_ab_c.py（默认只读）→ RESULT: A/B INTACT（exit 0）
$ python3 scripts/31_ckpt_manifest.py --check-release --release-file data/release_ckpts_a.json → RELEASE CKPT OK（exit 0）
$ shasum -a 256 -c release/SHA256SUMS && (cd release-b && shasum -a 256 -c SHA256SUMS) && (cd release-c && shasum -a 256 -c SHA256SUMS)
  → A/B/C 全 OK（exit 0）
$ python3 ../yiAgent/scripts/audit_projects.py --root /Users/wainshine/newAI --projects guangeti --no-write
  → 问题 0 项（P0=0 P1=0 P2=0 P3=0），exit 0
$ python3 ../yiAgent/scripts/check_handover.py --root /Users/wainshine/newAI --projects guangeti → 不合格 0，exit 0
$ python3 ../yiAgent/scripts/check_drift.py --root /Users/wainshine/newAI --projects guangeti → 漂移 0 项，exit 0
$ python3 ../yiAgent/scripts/check_claims.py --root . → 错误 0｜警告 0，exit 0
$ python3 ../yiAgent/scripts/check_links.py --root . → 42 处（missing-target=42，均为归档快照；活文档 0），exit 1（历史快照说明）
$ python3 ../yiAgent/scripts/check_boundary.py --all --baseline registry/boundary-baseline.json → 基线 70｜新增 0｜已修复 0，exit 0
$ python3 ../yiAgent/scripts/check_release.py --repo /Users/wainshine/newAI/guangeti → 阻断 1（tag/发布说明，A-13）｜警告 1，exit 1
$ git for-each-ref refs/tags --format='%(objecttype)' | sort | uniq -c → 20 commit（lightweight）
$ git ls-files -ci --exclude-standard → 空（tracked-but-ignored 0）
$ python3 -c "import json;d=json.load(open('audit/facts/frozen-hashes-2026-11-15T1418.json'));print(d['committed_in'])" → 174692c092b9ce258b86b2b5b0feed796813ebc1 (…；review-1214 回填)
```

| 复验项 | 做法 | 结果 |
|---|---|---|
| 抽查 R18-01 | `grep` HANDOVER 字段；`check_handover` | 通过（第 5/8/42 行；不合格 0） |
| 抽查 R18-02 | `grep` AGENTS 当前阶段；`check_claims` | 通过（第 152–153 行；错误 0） |
| 抽查 R18-03 | `grep` docs/README；`check_links` | 通过（第 57/62/86/91/92 行；活文档 0） |
| 抽查 R18-04 | `grep` README；`check.sh` | 通过（第 164 行；GATE OK） |
| 抽查 R18-05 | `grep` CHANGELOG | 通过（第 23/39/55 行） |
| 抽查 R18-06 | `grep` HANDOVER 环境状态；`git check-ignore`/`stat` | 通过（第 22 行；`.gitignore:61`；0600/120B） |
| 抽查 R18-07 | `grep` audit/facts/CHANGELOG | 通过（第 539/542/544 行） |
| 制品/三线 | `83`；`31 --check-release`；`shasum -a 256 -c release*/SHA256SUMS` | 通过（`A/B INTACT`；`RELEASE CKPT OK`；A/B/C 全 OK） |
| 字体 QA | `13_qa.py ...` | 通过（`20992/20992`；real-subset `2261/2261`；outline match OK） |
| 提交状态 | `git status --short`；`git log -1 --format='%an%n%B'` | 空；作者 `yiAgent`；trailer 齐全（提交后核对） |
| 是否引入新问题 | `audit_projects.py --projects guangeti --no-write` | 无新增（问题 0） |
| 测试门禁实跑 | `project_selfcheck --history --run-tests --json` 的 check_test_gate | 通过（exit 0；check.sh 9 tests + TERMS + DOC NUMBERS） |

- 复验人：治理侧/审计会话（待指派；本会话为自审方，不代签）｜复验日期：待定｜结论：**待复验**（R18-01～R18-07 已闭环；A-01 P0、A-13 P2 决策、R14-08 P3 结转待业主/编码轮）。
- 签字：不需要人工 md 签字；验收结论以治理仓 `reports/CURRENT.md` 与审计台账为准（AUD-27）。
