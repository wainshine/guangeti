# guangeti W2 审计回执 — 2026-12-01

> 回执ID：`RCPT-GGT-20261201-W2`｜对应扫描：`yiAgent/reports/w2-scan/verify/guangeti.yaml`
> 扫描汇总：`yiAgent/reports/w2-scan/SUMMARY.md`｜专项提示词：`yiAgent/reports/w2-scan/prompts/guangeti.md`
> 整改轮次：`W2`｜整改执行：W2 整改会话（编码）｜回执日期：`2026-12-01`｜复验状态：待治理仓 ACCEPTANCE
> 基线 HEAD：`fa7938a`（W2 扫描 HEAD）｜代码提交：`23339af`｜最终 HEAD：**本回执提交**（`git log -1`）
> 范围：只处理 W2 扫描项（`.env` 只读核对、TST-01 测试/门禁、归档断链说明）；不重建字体、不改业务数据、不改 `yiAgent`。

## 1. 整改项

| 问题ID | 等级 | 改了什么 | 文件 | commit | 验证命令 | 实际结果 | 状态 |
|---|---|---|---|---|---|---|---|
| W2-SEC-01 | P0（安全） | **未改文件**：只读核对 `.env` 未跟踪、未入库、已被 ignore；不打印/不删除 | 无（仅核对） | — | `git ls-files -- .env`；`git log --all --format=%H -- .env`；`git check-ignore -v .env`；`git status --porcelain --ignored -- .env` | 跟踪 0；历史 0；ignore 规则 `.gitignore:47:.env`；状态 `!! .env`；文件 120B，未读取明文 | **只报告，待业主外部轮换** |
| W2-TST-01 | P2（TST-01/TST-14） | 新增最小 `tests/`（punct_set、atomic_jsonl 共 9 用例）与 `scripts/check.sh` 本地门禁；实际执行 | `tests/test_punct_set.py`、`tests/test_atomic_jsonl.py`、`scripts/check.sh` | `23339af` | `bash scripts/check.sh`；`python3 ../yiAgent/scripts/check_test_gate.py --projects guangeti --run`；`python3 ../yiAgent/scripts/audit_projects.py --projects guangeti --no-write` | `Ran 9 tests ... OK` + `TERMS OK` + `DOC NUMBERS OK` + `GATE OK`，exit 0；`check_test_gate --run` exit 0；`audit_projects` 0 项（P0/P1/P2/P3=0） | **已闭环** |
| W2-LINK-01 | 提示（非审计项） | **不改归档文件**：42 处缺目标均为 `release*/README.md` 与 `work-c/*_backup/` 发布快照相对链接 | 无（仅核对） | — | `python3 ../yiAgent/scripts/check_links.py --root .` | 42 处，全部在归档目录；根/docs 活文档无新增断链 | 已核实为生成物误报，不阻塞 |
| W2-REG-01 | 提示（治理侧） | 不修改 registration：`registry` 的 `version_source` 仍写“待建 VERSION”，仓内 `VERSION=1.7.3` 已是唯一源 | 无（仅核对） | — | `cat VERSION`；`git ls-files VERSION VERSION.B VERSION.C` | 三文件均在；`VERSION=1.7.3` | 只报告，交治理仓校正 |
| W2-W1-RESIDUAL | 说明 | W1 的 13 项“部分完成”不在 W2 扫描范围（重建/C 线/历史文档/owner 裁决），本轮未动 | 无 | — | 见 `audit/r01/AUDIT-RECEIPT.md` §4 | 状态未变 | 不计入 W2 整改项 |

## 2. 安全项处置

- **W2-SEC-01（`.env`，OpenAI 风格 key）**：仅确认存在性/入库状态，**未读取、未打印、未提交、未删除、未修改**。
  - 证据：`git ls-files -- .env` 为空；`git log --all -- .env` 无记录；`.gitignore:47` 覆盖 `.env`；`git status --porcelain --ignored` 显示 `!! .env`。
  - 处置建议：由业主在外部系统轮换该 key，并确认 `.env` 永不入库；本仓不代换、不写入任何新值。
- 其他扫描项（name_tag/yiLoRA 等）不属本仓，未处理。
- 本会话未新增任何凭据/隐私数据；新增 tests 只使用公开常量与临时目录。

## 3. 门禁结果（实际执行）

```text
$ bash scripts/check.sh
Ran 9 tests in 0.007s
OK
TERMS OK ...
DOC NUMBERS OK (no stale/torn hash in current docs)
GATE OK
exit 0

$ python3 ../yiAgent/scripts/check_test_gate.py --projects guangeti --run
check_test_gate 1.0.0｜项目 1｜缺门禁/失败 0
  — guangeti: bash scripts/check.sh → exit 0

$ python3 ../yiAgent/scripts/audit_projects.py --projects guangeti --no-write --fail-on none
完成：1 个项目｜问题 0 项（P0=0 P1=0 P2=0 P3=0）
```

其他：

```text
check_handover --projects guangeti  → 不合格 0
check_drift --projects guangeti     → 漂移 0 项
83_verify_ab_c.py（只读）            → A/B INTACT
git status --porcelain              → 空
```

## 4. 交付状态

- **分支**：`main`（未建/切分支，未 push）。
- **基线 → 代码提交 → 最终 HEAD**：`fa7938a` → `23339af` → **本回执提交**。
- **新增 commit**：
  - `23339af test(gate): 补核心纯函数测试与本地门禁`（作者 `yiAgent <yiAgent@local>`，body 末含 `AI-Harness: DSH` / `AI-Model: deepseek-flash`）
  - 本回执提交（`git log -1`；同样作者/body 规范）
- **回执最后提交 == HEAD**：是（本文件所在提交即 HEAD；`git log -1 --format=%H -- audit/r02/AUDIT-RECEIPT.md` 等于 `git rev-parse HEAD`）。
- **工作区**：`git status --porcelain` 为空。
- **未改**：`yiAgent`、`build/`、`release*/`、`data/`、字体/zip 哈希。

## 5. 未闭环 / 需业主决定

| 项 | 状态 | 卡点 | 下一步 |
|---|---|---|---|
| W2-SEC-01 `.env` key | 未闭环（安全） | 需业主在外部系统轮换；本会话无权处理凭据 | 业主轮换并确认不提交 |
| W2-REG-01 registry version_source | 只报告 | 属 `yiAgent` registry，本仓不改 | 治理仓校正 |
| W1 13 项部分完成 | 非 W2 范围 | 重建/C 线/历史文档/owner 裁决 | 按 W1 回执 §4 排期 |
| 治理 W2 ACCEPTANCE | 待治理仓 | 需治理仓按 ACCEPTANCE 代签 | 交 `audit/r02/AUDIT-RECEIPT.md` |

## 6. 结论

W2 扫描给 guangeti 的 1 项审计问题（TST-01）已通过新增结构化测试与 `scripts/check.sh` 闭环；
`audit_projects` 0 项、`check_test_gate --run` exit 0、`check_handover`/`check_drift` 通过；
唯一未闭环安全项是 `.env` 的业主侧轮换（本会话只报告）。归档断链 42 处按快照误报登记，不改归档文件。
