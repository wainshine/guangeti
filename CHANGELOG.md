# 变更日志（CHANGELOG）

> 归属：主会话｜格式：Keep a Changelog 1.1.0｜版本语义：SemVer
> 关联：[README](README.md)、[project.md](project.md)、[AGENTS.md](AGENTS.md)、[DECISIONS.md](DECISIONS.md)
> 版本唯一源：`VERSION`（A 线）、`VERSION.B`、`VERSION.C`；本文件不定义当前版本。

## 条目格式

- 每条一行：`- 新增/变更/修复/移除/废弃/安全 <对象>（问题ID；影响：<范围>；验证：<命令>）`
- 只记用户或下游可感知的变化；实现细节记入实验记录，不在此重复。
- 已发布版本条目不改写；发现写错时在“未发布”新增修正条目。

## [未发布]

### 新增

- 新增 `tests/`（`punct_set`/`atomic_jsonl` 纯函数测试）与 `scripts/check.sh` 本地门禁（W2-TST-01；影响：TST-01/TST-14；验证：`bash scripts/check.sh` → 9 tests OK + TERMS OK）
- 新增 `HANDOVER.md`、`CHANGELOG.md`、`CONTRACTS.md`、`DECISIONS.md`、`project.md`、`docs/README.md` 与三线 `VERSION*`（W1 派发单 M-P1-1/2/3、M-P2-1/2/5/6；影响：仓库入口与审计；验证：`check_handover.py`、`audit_projects.py`）
- 新增 `audit/r01/AUDIT-RECEIPT.md`，逐条登记 W1 派发单问题状态（W1 派发单；影响：审计回执；验证：回执内命令）
- 新增 `audit/r02/AUDIT-RECEIPT.md`，逐条登记 W2 扫描项（W2 回执补记；影响：审计留痕；验证：回执内命令）
- 新增 `audit/review-1213/AUDIT-RECEIPT.md`（review-1213；影响：本轮自审留痕；验证：回执内命令）
- 新增 `audit/review-1214/AUDIT-RECEIPT.md`（review-1214；影响：本轮自审留痕；验证：回执内命令）
- 新增 `audit/review-1218/AUDIT-RECEIPT.md`（review-1218；影响：本轮自审留痕；验证：回执内命令）

### 变更

- `AGENTS.md` 补 C 线冻结门原则与“统计口径三查”，并明确 v1.4.0 仅为候选（W1 X-13/X-14；影响：交接规则；验证：97 术语检查）
- 发布流程改为确定性 zip（`zip -X` + 显式排序）、`95 --check` 硬核对，`13_qa` 支持 `--work`（W1 X-28；影响：发布可复现；验证：`95_compare_lines.py --check`）
- `31_ckpt_manifest.py` 新增 `--check-release` 只读硬闸；`14_package.py` 包内 README 加“发布快照”注记（W1 X-17/X-27；影响：发布门禁/包内说明；验证：`31 --check-release`）
- 新增 `scripts/109_generate_release.py`：从 `data/release-a.json` 读取主/补位 ckpt、阈值、res、simplify，校验 ckpt sha256，dry-run 打印单一 argv，`--confirm` 运行并核对 synthetic 行数（W1 X-12；影响：发布生成入口；验证：dry-run + limit=1 实跑）
- 新增 `scripts/108_e39_e40_metrics.py`：从保留的 `work/generated_v163/v164.jsonl` 复算 E39/E40 构成、集合差与 provenance 对账，落盘 `work/e39_e40_metrics.json` + `work/guard_log.jsonl`（W1 X-21；影响：发布决策证据；验证：脚本 exit 0、728/799/586 对账）
- 12 个多进程入口补线程 env（`OMP/MKL/OPENBLAS=1`）与 `--workers choices 1..8`（W1 X-32；影响：并发上限；验证：`py_compile`）
- 生成脚本 `10/60/77` 改为临时文件+原子替换+按 `char` 排序并断言行数，新增 `scripts/atomic_jsonl.py`；`36/61/78_fill_fallback*` 改为原子追加并断言行数；`10/60/77` 开输出前校验 ckpt 存在（W1 X-33；影响：生成失败不再毁旧产物；验证：helper 单测 + limit=1 实跑 + `py_compile`）
- 训练检查点写入 `meta`（argv/data/split/script sha256、git head、device、时间），新增 `--log` 日志落盘、`--fallback-json` 参数、生成输出按 `char` 排序（W1 X-36；影响：可追溯性；验证：1-step 训练落 `/tmp` 并读回 meta/日志）
- `docs/DATA.md` 补 A 线全版本 zip 校验和表与 P0-1 复现边界（W1 X-12/X-19；影响：发布台账；验证：`shasum -a 256`）
- 文档地图登记现有 docs 状态，区分现行/历史/废弃（W1 M-P2-2；影响：文档检索；验证：`docs/README.md` 自检）
- HANDOVER/AGENTS/README/文档地图对齐 review-1213 轮次与当前计划：`audit-baseline` 改为 commit、补 HANDOVER 必读指针、修正 PLAN-v1.5 历史定位（review-1213；影响：接手与检索；验证：`check_handover.py`、`97_check_terms.py`、`check_doc_numbers.py`）
- HANDOVER/AGENTS/文档地图/OPERATING 对齐 review-1214 轮次与 v13 基线文案；历史提示词补现行 git 口径注记（review-1214 R14-01～R14-06；影响：接手与规范一致性；验证：`check_handover.py`、`check_claims.py`、`check_links.py`）
- HANDOVER/AGENTS/文档地图/README 对齐 review-1218 轮次与 `cd54ac6` 基线；HANDOVER 环境状态补 `.env` 变量名与期限（SEC-06；R18-01～R18-06；影响：接手与规范一致性；验证：`check_handover.py`、`check_claims.py`、`check_links.py`）

### 修复

- 自审计修复：109 驱动 expected rows 改为 20,992−chosen（19,317），并核对 release synthetic 18,731；31 --check-release 逐项 OK 输出；AGENTS/DATA/PROJECT_STATE 补 109/31 流程（自审计 F1–F4；验证：109 dry-run/limit=1、31 B/C gate）
- 修复 Real/Regular 真字点结构差异的根因：`fontbuild.py` 将缓存起点归一为 tuple（X-11；影响：未来缓存构建；验证：`13_qa.py` outline match）
- `13_qa.py` 新增 Real⊆Regular 归一化轮廓断言，缺字/真实轮廓变化即 ABORT（X-11；影响：A 线发布 QA；验证：`13_qa.py` 输出 `real-subset outline match 2261/2261`）
- `97_check_terms.py` 扫描范围补 `OFL.txt`、`LICENSE`、`release*/OFL.txt`、`docs/REPORTS/*.md`（X-18/X-26；影响：许可/历史报告；验证：`97` 仍 `TERMS OK`）
- 修正 `docs/ERRATA.md` E8：仓库与当前发布包内 `OFL.txt` 已改为 `Ming manuscript`，旧包按发布快照保留（W1 X-18；影响：许可来源描述；验证：`unzip -p *.zip OFL.txt`）
- 修正 `docs/DATA.md` 的 `DATA-B/C.md` 路径与 `docs/EXPERIMENTS-B.md` 的 v1.2.0-B 发布说明指针（review-1213；影响：文档 claim/断链；验证：`check_claims.py` 0 错误）
- `audit/tools/check_doc_numbers.py` 的 A/B zip 哈希基准改为从 `data/release-*.json` 派生，避免副本过期（review-1213；影响：文档数字门禁；验证：`bash scripts/check.sh`）
- 修正 `AGENTS.md` git 约束：只禁 `pull`/`push`/`reset`/`checkout`，授权整改/编码会话可本地 commit（业主 2026-12-13 澄清；A-10；影响：提交流程；验证：GIT-14 作者/ trailer）
- 补齐 D-032 git 口径：不要求 GitHub CLI、GitHub Desktop 可用、pull 不是 commit 前置（A-12；影响：接手/提交；验证：`grep` AGENTS/OPERATING）
- `.gitignore` 增加 `models/`、`weights/`、`*.pt`/`*.pth`/`*.ckpt`/`*.npz`/`*.pkl` 等兜底（A-11；影响：防模型权重误入库；验证：`git check-ignore` + `git ls-files -ci`）
- 回填 v13 冻结台账 `committed_in=174692c` 并记入 `audit/facts/CHANGELOG.md`（review-1214 R14-07；影响：外部冻结台账可追溯；验证：`git log --diff-filter=A -- audit/facts/frozen-hashes-2026-11-15T1418.json`）
- 根 `README.md` 补「測試與門禁」声明并标注本轮 review-1214；`docs/README.md` 第 30 行 README 最后更新同步 2026-12-14；HANDOVER 同步差异核对记录（review-1214 差异核对，提交 `8dfad61`；影响：README 与实际门禁一致；验证：`bash scripts/check.sh`）
- 同步 review-1218 文档轮次：docs/README 登记 review-1218 回执并降 review-1214 为历史；README 门禁标注、AGENTS 当前计划、CHANGELOG 与 `audit/facts/CHANGELOG.md` 同轮更新（review-1218 R18-01～R18-07；影响：本轮入口文档一致；验证：`grep review-1218`、`bash scripts/check.sh`）

## [v1.7.3] - 2026-11-15

### 新增

- A 线纳入 586 个 `real_single` 真迹，真迹总数 1,675→**2,261**（W1 派发单；影响：Real/Regular 构建；验证：`release/provenance.json` real 计数）

### 变更

- A 线发布检查点定为 `m2wt_ep090` + 补位 `m2_ep080`，阈值 −0.05/−0.45（影响：合成字构成；验证：`data/release-a.json`）

## [v1.7.2] - 2026-10-30

### 变更

- 字集口径定稿：20,992 + 42 = `cmap` 21,034；撤出 `U+201C/U+201D`（影响：全部发布字体；验证：`13_qa.py`）

### 修复

- 孔洞抽样口径更正为 n=200 的 1.4%（旧 0.7% 不可复现，见 ERRATA E11）

## [B v1.2.5] - 2026-11-15

### 变更

- 删除建真迹时的 `--hole-repair`（不再按文楷补孔，写本不封口是风格）；中缝压缩重采样 72 字（影响：B Regular/Real；验证：`work-b/diff_v124_v125.json` changed 420）

### 修复

- 修 4 个标签污染导致的错字（茈/竅/簦/唏）；剩余 5 个已知错字在发布说明披露（影响：B 发布质量；验证：`docs/RELEASE-v1.2.5-B.md`）

## [C v1.4.0] - 2026-11-15

### 变更

- 清理 11 个已确认坏字，真迹 5,257→**5,250**；用 ep090 重新生成；C-Q10 初测 139 个 regression 全部回退 v1.3.0（影响：C 候选；验证：`work-c/qa/version-diff/C-Q10-REPORT.md`）

### 说明

- 本版为候选/技术预览：GAN 指标不优于 v1.3.0，完整质量门未签；不宣称质量提升（见 [DECISIONS D-005](DECISIONS.md#d-005)）

## [C v1.3.0] - 2026-11-02

### 变更

- C 线清理 20 个全坏格，真迹 5,302→5,257；ep090 发布；发布 QA 通过、冻结四级门未过（影响：C 稳定版；验证：`docs/RELEASE-v1.3.0-C.md`）

## 约定与指针

| 主题 | 位置 |
|---|---|
| 版本号规则 | 治理仓 `docs/03-版本与发布.md` |
| 发版流程与签字 | [AGENTS.md](AGENTS.md)「发布流程」 |
| 关键取舍 | [DECISIONS.md](DECISIONS.md) |
| 规格变化 | [project.md](project.md)「变更记录」 |
