# guangeti 交接文档（HANDOVER）

> 文档ID：`GGT-HO-001`｜状态：生效｜归属：主会话｜生效：`2026-11-30`
> 更新：`2026-12-18 19:41`｜更新者：review-1218 自审会话（lead）｜session_type：审计/整改
> session-id：`review-1218/guangeti/lead`｜goal：完成 review-1218 自审→自修→自验，落 `audit/review-1218/AUDIT-RECEIPT.md`
> 下一步执行者：主会话（回执复验/提交协调）｜writer/until：`lead` / `2026-12-18 23:59`
> known_gaps：`.env` 仍含 key，待业主决定轮换/删除（P0）；20 个历史 tag 全 lightweight，待业主决策（P2）；`check_release` 仍报缺 `docs/releases/v1.7.3/`；P0-1/P0-2/X-11/X-12/X-13 待业主决策或重跑；`scripts/atomic_jsonl.py:39` 文件句柄未关闭（P3，待编码轮）
> audit-round：`review-1218`｜audit-baseline：`cd54ac6`（本轮自审对象 commit；上一轮 review-1214 回执 `audit/review-1214/AUDIT-RECEIPT.md`；review-1214 整改提交 `726d459`；review-1218 整改提交 `769e43a`；回执回填提交见 `git log -1`）
> 关联：[README](README.md)、[project.md](project.md)、[CHANGELOG](CHANGELOG.md)、[AGENTS](AGENTS.md)、[本轮回执](audit/review-1218/AUDIT-RECEIPT.md)

## 1. 状态快照

| 项 | 值 |
|---|---|
| 当前版本 | A `1.7.3` / B `1.2.5` / C `1.4.0`（唯一源：`VERSION`、`VERSION.B`、`VERSION.C`） |
| Git 分支 / HEAD | `main` / 以 `git log -1` 为准（本轮自审基线 `cd54ac6`；review-1218 整改提交 `769e43a`；本轮回执回填提交见 HEAD） |
| 未提交改动 | **无**：本轮改动按 D-032/GIT-14 本地提交（不 push/pull） |
| 版本域 | 产品版本（三产品线同仓） |
| 最近一次验证 | `project_selfcheck --history --run-tests --json` → 仅 `check_secrets` FAIL（`.env`，继承 P0）；`audit_evidence_dir` OK；`bash scripts/check.sh` → GATE OK；`13_qa` 20992/20992 + real-subset 2261/2261；`83` A/B INTACT；`31 --check-release` OK；`shasum -a 256 -c release*/SHA256SUMS` 全 OK（2026-12-18） |
| 已知失败/报错 | `check_secrets`：`.env` 含 OpenAI 风格 key（未跟踪/无历史，待业主书面批准）；`check_release`：历史 tag 全 lightweight、缺 `docs/releases/v1.7.3/`；`check_links` 42 处归档快照 |
| 后台任务 | 无 |
| 环境状态 | Python 3.14 + fontTools/numpy 可用；源 PDF 与 `data/base/` 字体已就位；不动 `data/vendor/zi2zi-JiT`；本地 `.env`（gitignored，0600，mtime 2026-10-30）已配置 `VISION_API_KEY` / `VISION_BASE_URL` / `VISION_MODEL`（只记变量名，不记值）；轮换日期未见记录（按 90 天约至 2027-01-28，待业主确认） |

**未提交改动明细**：无；提交后 `git status --short` 为空。

**最近完成的事**（按时间倒序，最多 5 条）：

1. review-1218 自审（2026-12-18）：复跑 `project_selfcheck --history --run-tests --json`（仅 `check_secrets` FAIL，`.env` P0 继承）、`audit_projects`、`check_handover`/`check_drift`/`check_claims`/`check_boundary`、`check.sh`、`13_qa`、`83`、`31`、`SHA256SUMS`；同步 review-1218 文档（HANDOVER/AGENTS/README/docs/README/CHANGELOG，并补 HANDOVER 环境变量名）；回执 `audit/review-1218/AUDIT-RECEIPT.md`（新增 R18-01～R18-07 已闭环；A-01/A-13/R14-08 遗留）；按 GIT-14 本地提交，回执回填见 HEAD。
2. review-1214 自审（2026-12-14）：复核 `project_selfcheck.py`、`audit_projects.py`、`check_handover`/`check_drift`/`check_claims`/`check_links`、`check.sh`、`13_qa`、`83`、`31`、`SHA256SUMS`；刷新 review-1214 轮次、文档地图、AGENTS 三线口径与当前计划、OPERATING 基线文案、历史提示词现行 git 口径、v13 `committed_in` 回填；回执 `audit/review-1214/AUDIT-RECEIPT.md`；按 GIT-14 本地提交 `726d459`（差异核对补 README 门禁声明 `8dfad61`、复核记录 `cd54ac6`）。
3. review-1213 复核（2026-12-14）：清点 `.env` 影响面与 20 个 lightweight tag；按 D-031 确认无 `evidence/` 目录；补 `.gitignore` 模型/权重兜底；按 D-032 补 AGENTS/OPERATING 的 GitHub Desktop/pull 前置口径；回执追加 A-11～A-13（`54ec0c8`）。
4. W2 收口（2026-12-01）：新增 `tests/`（9 用例）与 `scripts/check.sh`，`check_test_gate --run` 通过；回执 `audit/r02/AUDIT-RECEIPT.md` 提交 `99518d5`。
5. 自审计 F1–F4 与 W1 回执（2026-11-30）：`audit/r01/SELF-AUDIT-2026-11-30.md`、`audit/r01/AUDIT-RECEIPT.md`；P0-2 根因修复（fontbuild 归一 tuple）+ `13_qa` 归一化 Real⊆Regular 断言（2,261/2,261 通过），历史 TTF 未重建。

## 2. 待办

| 优先级 | 事项 | 下一步动作（可直接执行） | 验收标准 | 阻塞/依赖 |
|---|---|---|---|---|
| P0 | `.env` key | 业主书面选择处置：外部轮换后删除/移出仓库，或登记风险接受；本仓不读取值、不删除、不改文件 | 决策记录 + 轮换记录由业主保存；`check_secrets` 不再命中 | 业主决定（建议 2026-12-25 前答复；按 mtime 90 天约至 2027-01-28） |
| P0 | X-11 Real/Regular 轮廓一致 | 所有者选定方案（①重发版 / ②最小修复+ERRATA / ③流程冻结）；代码+断言已落地 | 方案记录在 `audit/r01/AUDIT-RECEIPT.md`；历史 TTF 重算或书面冻结 | 所有者决策 |
| P0 | X-12 release-a 复现边界 | 文档已写清“只复现字形子集、不重生成合成字”；全量重生成待执行 | 全链重跑并更新 release-a/DATA/哈希 | 需重跑全链，阻塞 |
| P0 | X-13 C 冻结门 | AGENTS 已有 §5.1 原则/统计口径三查；`real_rejected.jsonl` 重建 | 文档条目 + 数据文件 | 数据文件属业务数据，阻塞 |
| P1 | review-1218 回执复验 | 交治理侧只读抽检（回执已提交，见 HEAD） | `audit/review-1218/AUDIT-RECEIPT.md` 落盘且复跑证据一致 | 治理侧复验 |
| P2 | 历史 tag 决策 | 业主在 A-13 三个选项中书面选择；不移动/删除现有 tag；另缺 `docs/releases/v1.7.3/`（check_release REL-01） | 决策记录 + 下一版 tag 按 VER-12；`check_release` 阻断清零 | 业主决策 |
| P1 | 代码批剩余（X-12 全量重生成、X-21 原始原因码、X-32 的 51 脚、X-36 日志默认路径） | 主体已处理；剩余需重跑/生成链/脏文件 | 代码批 + 验收 | 业主确认 |
| P1 | 评估契约/评测器 v2/D1/D2 | 本轮不改代码；另立计划，等所有者确认边界 | 计划文档 | 所有者确认 |
| P2 | 历史文档数字清理 | DATA/DATA-B/C、RELEASE 历史说明按 ERRATA 只追加 | 97 术语检查 | B/C 既有脏文件先由 owner 提交 |
| P3 | `scripts/atomic_jsonl.py:39` 句柄警告 | 编码轮改用上下文管理器关闭临时文件（会触发 OPERATING §5 基线漂移，需一并建 v14 快照） | `check.sh` 无 `ResourceWarning`；v14 台账 | 编码轮 / A 线 |
| P3 | 工作区残留 | 本轮改动已随整改提交落盘 | `git status --short` 为空 | 已完成 |

## 3. 决策与坑

本节记录接手必须知道的取舍与隐性知识；决策明细见 [DECISIONS.md](DECISIONS.md)，坑按“症状/触发/根因/规避/状态”一行一条。

### 3.1 最近决策

| ID | 决策 | 原因 | 记录位置 |
|---|---|---|---|
| D-001 | 三线独立字体家族、独立训练与版本 | 三书书写者/场合不同，跨线不可比 | [DECISIONS](DECISIONS.md#d-001) |
| D-003 | 合成字主线用 zi2zi-GAN，ribbon 只作回退 | GAN 干净集指标更好，旧拓扑闸门循环论证 | [DECISIONS](DECISIONS.md#d-003) |
| D-004 | 孔洞只作诊断，不作质量门 | 孔洞随写本开口/分辨率摆动 | [DECISIONS](DECISIONS.md#d-004) |
| D-005 | C v1.4.0 按候选/技术预览 | GAN 指标未优于 v1.3.0，质量门未签 | [DECISIONS](DECISIONS.md#d-005) |

### 3.2 坑

| 症状 | 触发条件 | 原因 | 规避/解决 | 状态 |
|---|---|---|---|---|
| 按 AGENTS 发布流程重跑 `07 --reuse-contours` 得到的 Real 与发布版哈希不同 | 使用缓存路径 | `fontbuild.py` 未把缓存点归一为 tuple，多一个隐式闭合点 | 根因已修（tuple）+ 13_qa 归一化断言；历史制品未重建，下次发版重算哈希 | 已修代码/未重建（X-11） |
| `data/release-a.json` 的 reproduce 行不能重建合成字 | 按该行执行 | 只覆盖 07→11→标点→QA，未含 `10_generate`；19,317 字来自混合参数 | 文档写明边界；统一生成驱动属代码批 | 未修（X-12） |
| 孔洞数被当质量指标 | 比较版本/抽样 | 写本开口与二值化分辨率影响大 | 只作诊断，见 ERRATA E11 | 已修（文档） |
| 干净集被用于选 checkpoint/阈值 | 历史实验 | clean617/clean629 被反复用于选择 | 在评估契约中降级为 dev/regression；新 test 另行冻结 | 未修（评估批） |
| `project_selfcheck` 报 `check_secrets` critical/high | 在仓库根跑自检 | `.env` 含真实 key，未跟踪/已被 ignore、无 git 历史 | 不读取/不删除；由业主外部轮换，回执登记为 P0 | 未修（待业主） |
| 按 AGENTS 误判“不能提交” | 交接/自审收口 | 规则原写“不要执行任何 git 写操作”，与业主 2026-12-13 澄清（只禁 pull/push、不禁止本地 commit）不一致 | 改为只禁 `pull`/`push`/`reset`/`checkout`/改历史；补 D-032 口径（GitHub CLI 非必需、Desktop 可用、pull 非前置）；按 GIT-14 执行 | 已修（A-10/A-12） |
| 历史 tag 全为 lightweight | 发版/tag 审计 | 早期直接 `git tag` 未用 `-a`，命名 `v1.x`；VER-12 要求 annotated + 多产品线“产品名-vX.Y.Z” | 不移动/不删除；待业主按 A-13 决策；下一版按 VER-12 执行 | 未修（待业主） |
| 提交信息 | 编码/整改会话 | 治理仓 GIT-12 要求 type(scope)+中文 subject；GIT-14 要求作者 `yiAgent` + body trailer | 每批一个 commit，body 带问题ID + `AI-Harness`/`AI-Model`；不 push/不切分支 | 已执行 |
| 轮次/规则元数据滞后 | 新复核轮开始 | 回执轮次更新只改轮次，未同步 HANDOVER/AGENTS/文档地图/OPERATING 基线文案/历史提示词；v13 `committed_in` 未回填 | review-1214/1218 按治理仓 docs/14 §14.3.1 步骤 6 统一刷新（R14-01～R14-07；R18-01～R18-05） | 已修 |
| HANDOVER 未登记凭据变量名与轮换日期 | 按 SEC-06 检查交接 | “环境状态”只写依赖与数据，未列 `.env` 文件名、环境变量名或轮换日期 | review-1218 补 `.env`（gitignored，0600）、`VISION_API_KEY`/`VISION_BASE_URL`/`VISION_MODEL`（只记名不记值）与 90 天约至 2027-01-28 | 已修（R18-06） |
| `check.sh` 输出 `ResourceWarning` | 跑 `tests/test_atomic_jsonl.py` 的计数断言 | `scripts/atomic_jsonl.py:39` 打开临时文件未关闭（测试亦有裸 `open`） | 记入待办 P3；改 `scripts/` 会触发基线漂移，留给编码轮 | 未修（R14-08，范围外） |

## 4. 验证命令

```bash
# 本仓门禁（约 5 秒）
bash scripts/check.sh

# 治理仓只读自检（约 20 秒；本轮结果见 audit/review-1218/AUDIT-RECEIPT.md）
cd /Users/wainshine/newAI/yiAgent
python3 scripts/project_selfcheck.py --project guangeti --history --run-tests --json
python3 scripts/audit_projects.py --root /Users/wainshine/newAI --projects guangeti --no-write
python3 scripts/check_handover.py --root /Users/wainshine/newAI --projects guangeti
python3 scripts/check_release.py --repo /Users/wainshine/newAI/guangeti   # tag/发布就绪（只读）

# tag 类型盘点（只读；A-13 决策用）
git for-each-ref refs/tags --format='%(refname:short)|%(objecttype)|%(taggername)|%(objectname:short)'

# 制品/字体复核（只读）
cd /Users/wainshine/newAI/guangeti
python3 scripts/13_qa.py --font build/GuanGeKai-Regular.ttf --real build/GuanGeKai-Real.ttf --work work --outdir /tmp/qa
python3 scripts/83_verify_ab_c.py
cd release && shasum -a 256 -c SHA256SUMS
```

| 验证项 | 命令 | 期望结果 | 上次结果 |
|---|---|---|---|
| 交接完整 | `check_handover.py --projects guangeti` | 不合格 0 | 2026-12-18 通过 |
| 本地门禁 | `bash scripts/check.sh` | 9 tests OK + TERMS OK + DOC NUMBERS OK（当前有 5 条 ResourceWarning，见待办） | 2026-12-18 通过（含 R14-08 警告） |
| 自服务自检 | `project_selfcheck.py --project guangeti --history --run-tests --json` | 仅 `check_secrets` 失败（`.env` P0）；`audit_evidence_dir` exit 0；dirty=false | 2026-12-18 FAIL（已知） |
| 文档健康 | `audit_projects.py --projects guangeti --no-write` | 问题 0（dirty=false） | 2026-12-18 通过 |
| 文档 claim | `check_claims.py --root .` | 错误 0 | 2026-12-18 通过 |
| 跨仓边界 | `check_boundary.py --all --baseline registry/boundary-baseline.json` | 新增 0 | 2026-12-18 通过（基线 70） |
| 术语 | `97_check_terms.py` | `TERMS OK` | 2026-12-18 通过 |
| 数字台账 | `audit/tools/check_doc_numbers.py` | `DOC NUMBERS OK` | 2026-12-18 通过 |
| 制品/三线完整性 | `83_verify_ab_c.py`（默认只读） | `A/B INTACT` | 2026-12-18 通过 |
| 校验和 | `shasum -a 256 -c release*/SHA256SUMS` | A/B/C 全 OK | 2026-12-18 通过 |
| 字体 QA | `13_qa.py --font build/GuanGeKai-Regular.ttf` | `20992/20992`；`real-subset ... OK` | 2026-12-18 通过 |
| 断链 | `check_links.py --root .` | 活文档 0；42 处均在归档快照 | 2026-12-18 说明 |
| 提交门禁 | `git log -1 --format='%an%n%B'` | 作者 `yiAgent`；body 含问题ID、`AI-Harness`/`AI-Model` | 2026-12-18 通过 |
| 证据合规（D-031） | `project_selfcheck` 的 `audit_evidence_dir` | `无 evidence/ 目录`；回执单文件 | 2026-12-18 通过 |
| 历史 tag | `git for-each-ref …`；`check_release.py --repo …` | 20 个 lightweight；待业主决策，不移动/删除；`check_release` 阻断 1（tag + 缺 `docs/releases/v1.7.3/`） | 2026-12-18 记录 |
| `.gitignore` 兜底 | `git check-ignore -v models/ …`；`git ls-files -ci` | 12 类命中；tracked-but-ignored 0 | 2026-12-18 通过 |
| 冻结台账 v13 | `git log --diff-filter=A -- audit/facts/frozen-hashes-2026-11-15T1418.json`；读取 `committed_in` | `committed_in` 回填 `174692c` | 2026-12-18 通过 |

## 5. 下一步第一个动作

**动作**：把 `audit/review-1218/AUDIT-RECEIPT.md` 交治理仓只读抽检；请业主对 A-01（`.env` 轮换/删除）与 A-13（历史 tag）给出书面决定。

**为什么是它**：本轮自审新增 R18-01～R18-07 已按 D-032/GIT-14 本地提交（未 push）；除 `.env`（P0）、历史 tag 决策与范围外的 `scripts/atomic_jsonl.py` 警告外，其余门禁/证据均已通过，剩余动作都需要业主书面决定。

**做完后的预期状态**：工作区 clean、`.env` 处理完成、tag 决策登记；`project_selfcheck` 的 `check_secrets` 不再命中；治理侧在 `reports/CURRENT.md` 登记本轮结论（自审不替代 L2）。

**如果做不下去**：先跑第 4 节检查收集现状；把阻塞原因写回 `audit/review-1218/AUDIT-RECEIPT.md`，不擅自删除 `.env` 或重建字体。
