# 自审计报告 — 2026-11-30（W1 整改批次）

> 报告ID：`SA-GGT-20261130-01`｜触发：用户询问“继续还是自审计”；结论：先自审计再继续
> 范围：开工基线 `174692c` → 当前 `d2ab512`（本轮整改新增的文档与代码）
> 性质：**只读复核 + 已修复自发现问题**；不训练、不重生成、不重打包、不 push。

## 1. 审计范围与方法

- **对象**：W1 整改以来的 12 个 commit，43 个文件变更（19 个文档/入口 + 24 个脚本）。
- **方法**：
  1. `git diff 174692c..HEAD` 静态审阅脚本变更，重点看异常处理/计数/输出顺序；
  2. `python3 -m compileall -q scripts` 全量编译；
  3. 对可执行脚本做功能矩阵（见 §3）；
  4. 验证构建/发布/数据制品未被改动；
  5. 复核回执中的“已验证”声明是否有可复现证据。

## 2. 发现与修复

| ID | 级别 | 发现 | 影响 | 修复 | 状态 |
|---|---|---|---|---|---|
| F1 | P1（自引入） | `109_generate_release.py` 用 `release-a.counts.synthetic=18,731` 核对行数，但 `10_generate` 只排除 `chosen.jsonl` 的 1,675 字，实际输出 **19,317** 行；586 个 `real_single` 是后续 `11_build_full` 覆盖的 | 全量 `--confirm` 会错误中止 | 改为 `expected_rows = 20,992 − chosen = 19,317`，并校验 `expected_rows − real_single(586) == synthetic(18,731)` | **已修** `d2ab512` |
| F2 | P2（自引入） | `31 --check-release` 的逐项 `OK` 打印写在 `if ok:` 里；一旦前面某项失败，后续通过项也不打印 | 排查误导 | 改用逐项 `item_ok` | **已修** `d2ab512` |
| F3 | P2 | AGENTS 发布流程未引用新的 `109` 驱动，也未放 `31 --check-release` 命令 | 新工具不可发现 | 流程补 `109 --dry-run` 与 `31 --check-release` | **已修** `d2ab512` |
| F4 | P2 | `DATA.md`/`AGENTS.md`/`PROJECT_STATE.md` 仍写“统一生成驱动未完成”，与 `109` 已落地矛盾 | 文档自相矛盾 | 改为“驱动已落地；历史 19,317 字尚未全量重生成/核验” | **已修** `d2ab512` |
| F5 | P2（残留） | `14_package.py` 的包内 README 注记未实际打包验证（运行会写 `release/`） | 注记逻辑未经端到端验证 | 留待下次受控打包；当前只做语法检查 | 未验证 |
| F6 | P2（残留） | 并发 env 未加入 `scripts/51_segment_b.py`（开工前既有未提交改动） | 该脚本仍缺 env 块（worker 已有 `cv2.setNumThreads`） | 不动脏文件；回执已登记 | 阻塞 |
| F7 | P3（残留） | 训练日志需显式 `--log`，未自动落 `work/logs/` | 默认训练仍只打印 stdout | 可后续加默认路径；当前不改变默认行为 | 排期 |
| F8 | P3（残留） | `97_check_terms.py` 新扫 `docs/REPORTS/` 后出现 1 处历史“刻本”，按 legacy 报告不阻断 | 预期行为 | 保留 legacy 分类 | 已接受 |
| F9 | 信息 | `check_links.py` 仍报 42 处 missing-target，全部在 `release*/README.md`（发布快照）与 `work-c/*_backup/` | 不新增断链；根/docs 无新断链 | 随下一版 `14_package` 处理 | 已登记 |

## 3. 验证矩阵（2026-11-30 实跑）

| 检查 | 命令 | 结果 |
|---|---|---|
| 全脚本编译 | `python3 -m compileall -q scripts` | exit 0 |
| A 线 QA | `python3 scripts/13_qa.py --font build/GuanGeKai-Regular.ttf --real build/GuanGeKai-Real.ttf --work work --outdir /tmp/qa-self` | coverage 20,992；`real-subset glyphs 2261 cmap 2261 -> OK`；`outline match 2261/2261 -> OK` |
| 发布检查点硬闸 A/B/C | `31_ckpt_manifest.py --check-release --release-file data/release_ckpts_{a,b,c}.json --ckpt-dir {work,work-b,work-c}/ckpt` | 三线均 `RELEASE CKPT OK` |
| 发布检查点负例 | 同命令 + 不存在 checkpoint | `RELEASE CKPT FAILED`，exit 1 |
| 生成驱动 dry-run | `python3 scripts/109_generate_release.py` | `expected_rows 19317`、`expected_synthetic 18731`、`DRY-RUN` |
| 生成驱动实跑（1 字） | `109 --confirm --limit 1 --out /tmp/g109b.jsonl` | exit 0，生成 1 行，未写仓库 |
| 原子写/排序/追加 | `atomic_lines`/`atomic_append_lines` 单测 | 写入、按码位排序、追加、失败保留旧文件、tmp 清理 全通过 |
| 术语/数字 | `97_check_terms.py`；`audit/tools/check_doc_numbers.py` | `TERMS OK`；`DOC NUMBERS OK` |
| 三线制品 | `83_verify_ab_c.py`（默认只读） | `A/B INTACT`，exit 0 |
| 交接 | `check_handover.py --projects guangeti` | 不合格 0 |
| 治理审计 | `audit_projects.py --no-write` | 2 项（P2 tests / P3 dirty，均范围外） |
| 文档漂移 | `check_drift.py --projects guangeti` | 漂移 0 |
| 链接 | `check_links.py --root guangeti` | 42 处（同 F9，无新增） |

## 4. 制品与工作区完整性

- `build/` 四线字体哈希未变（A Regular `89120d52…`、Real `59b1154d…`；B `544ce807…`；C `8132f15f…`）。
- `release/`、`release-b/`、`release-c/`、`data/` 在本轮 diff 中 **0 文件变更**。
- 工作区已 clean：owner 用 `c2cef7a` 提交了 16 个开工前既有文件（8 M + 8 ??，按历史文档处理），本轮未改这些文件。
- 临时测试产物只写 `/tmp`（已清理）；`work/e39_e40_metrics.json`、`work/guard_log.jsonl` 为 `work/` 派生证据，不入库。

## 5. 结论

- 本轮自审计**发现并修复 4 个问题**（F1–F4），其中 F1 是会导致全量生成驱动错误中止的真实缺陷。
- 修复后：编译全绿、A 线 QA 通过、A/B/C 发布检查点硬闸通过、三线制品完整、术语/数字/交接检查通过。
- **未验证项**：全量 `109 --confirm`、实际打包（14_package）、完整训练/生成链未执行；这些属于重建/发布动作，需 owner 批准后另行受控执行。
- **建议**：继续做剩余的 C 线执行清单或受控全量重生成前，先按本报告 §3 重跑矩阵；本报告不构成发布批准。
