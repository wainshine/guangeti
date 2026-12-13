# guangeti 交接文档（HANDOVER）

> 文档ID：`GGT-HO-001`｜状态：生效｜归属：主会话｜生效：`2026-11-30`
> 更新：`2026-12-13 23:00`｜更新者：review-1213 自审会话（lead）｜session_type：审计/整改
> session-id：`review-1213/guangeti/lead`｜goal：完成 review-1213 自审→自修→自验，落 `audit/review-1213/AUDIT-RECEIPT.md`
> 下一步执行者：主会话（回执复验/提交协调）｜writer/until：`lead` / `2026-12-13 23:00`
> known_gaps：`.env` 仍含 key，待业主外部轮换；回执待治理侧抽检；P0-1 历史合成字未全量重生成；P0-2 历史 TTF 未重建；评估契约/D1/D2 待业主确认
> audit-round：`review-1213`｜audit-baseline：`99518d5`（本轮自审对象 commit；整改提交 `58c4398`，回执回填提交见 `git log -1`；上一轮 W2 回执 `audit/r02/AUDIT-RECEIPT.md`）
> 关联：[README](README.md)、[project.md](project.md)、[CHANGELOG](CHANGELOG.md)、[AGENTS](AGENTS.md)、[本轮回执](audit/review-1213/AUDIT-RECEIPT.md)

## 1. 状态快照

| 项 | 值 |
|---|---|
| 当前版本 | A `1.7.3` / B `1.2.5` / C `1.4.0`（唯一源：`VERSION`、`VERSION.B`、`VERSION.C`） |
| Git 分支 / HEAD | `main` / `58c4398`（整改提交；回执回填提交见 `git log -1`；自审对象 `99518d5`） |
| 未提交改动 | **无**：本轮整改已按业主 2026-12-13 澄清（只禁 `pull`/`push`，不禁止本地 commit）按 GIT-14 提交 |
| 版本域 | 产品版本（三产品线同仓） |
| 最近一次验证 | `bash scripts/check.sh` → 9 tests OK + TERMS OK + DOC NUMBERS OK + GATE OK（2026-12-13） |
| 已知失败/报错 | `project_selfcheck` 仅 `check_secrets` 失败：`.env` 含 OpenAI 风格 key（未跟踪/无历史）；`check_links` 42 处均归档快照 |
| 后台任务 | 无 |
| 环境状态 | Python 3.14 + fontTools/numpy 可用；源 PDF 与 `data/base/` 字体已就位；不动 `data/vendor/zi2zi-JiT` |

**未提交改动明细**：无；提交后 `git status --short` 为空。

**最近完成的事**（按时间倒序）：

1. review-1213 自审（2026-12-13）：`project_selfcheck.py --json`、`audit_projects.py`、`check_handover`/`check_drift`/`check_claims`、`13_qa`、`83`、`release*/SHA256SUMS` 复核；修复文档 claim/交接/地图/门禁基准问题，回执 `audit/review-1213/AUDIT-RECEIPT.md`；按业主澄清修正 AGENTS/OPERATING git 规则并按 GIT-14 本地提交 `58c4398`（不 push）。
2. W2 收口（2026-12-01）：新增 `tests/`（9 用例）与 `scripts/check.sh`，`check_test_gate --run` 通过；回执 `audit/r02/AUDIT-RECEIPT.md` 提交 `99518d5`。
3. 自审计 F1–F4 与 W1 回执（2026-11-30）：`audit/r01/SELF-AUDIT-2026-11-30.md`、`audit/r01/AUDIT-RECEIPT.md`。
4. P0-2 根因修复（fontbuild 归一 tuple）+ `13_qa` 归一化 Real⊆Regular 断言（2,261/2,261 通过）；历史 TTF 未重建。
5. 只读复核 A/B/C 数据口径、M2-B 训练对象与 evaluator/test 污染，形成 `EVAL-CONTRACT`/D1/D2 计划草案（未写仓）。

## 2. 待办

| 优先级 | 事项 | 下一步动作（可直接执行） | 验收标准 | 阻塞/依赖 |
|---|---|---|---|---|
| P0 | `.env` key | 业主在外部系统轮换并确认不提交；本仓不删除/不改文件 | 轮换记录由业主保存；`check_secrets` 不再命中 | 业主 |
| P0 | X-11 Real/Regular 轮廓一致 | 所有者选定方案（①重发版 / ②最小修复+ERRATA / ③流程冻结）；代码+断言已落地 | 方案记录在 `audit/r01/AUDIT-RECEIPT.md`；历史 TTF 重算或书面冻结 | 所有者决策 |
| P0 | X-12 release-a 复现边界 | 文档已写清“只复现字形子集、不重生成合成字”；全量重生成待执行 | 全链重跑并更新 release-a/DATA/哈希 | 需重跑全链，阻塞 |
| P0 | X-13 C 冻结门 | AGENTS 已有 §5.1 原则/统计口径三查；`real_rejected.jsonl` 重建 | 文档条目 + 数据文件 | 数据文件属业务数据，阻塞 |
| P1 | review-1213 回执复验 | 交治理侧抽检（整改/回执已提交，见 HEAD） | `audit/review-1213/AUDIT-RECEIPT.md` 落盘且复跑证据一致 | 治理侧复验 |
| P1 | 代码批剩余（X-12 全量重生成、X-21 原始原因码、X-32 的 51 脚、X-36 日志默认路径） | 主体已处理；剩余需重跑/生成链/脏文件 | 代码批 + 验收 | 业主确认 |
| P1 | 评估契约/评测器 v2/D1/D2 | 本轮不改代码；另立计划，等所有者确认边界 | 计划文档 | 所有者确认 |
| P2 | 历史文档数字清理 | DATA/DATA-B/C、RELEASE 历史说明按 ERRATA 只追加 | 97 术语检查 | B/C 既有脏文件先由 owner 提交 |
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
| 按 AGENTS 误判“不能提交” | 交接/自审收口 | 规则原写“不要执行任何 git 写操作”，与业主 2026-12-13 澄清（只禁 pull/push、不禁止本地 commit）不一致 | 改为只禁 `pull`/`push`/`reset`/`checkout`，授权整改/编码会话可本地 commit；按 GIT-14 作者/ trailer 执行 | 已修（A-10） |
| 提交信息 | 编码/整改会话 | 治理仓 GIT-12 要求 type(scope)+中文 subject；GIT-14 要求作者 `yiAgent` + body trailer | 每批一个 commit，body 带问题ID + `AI-Harness`/`AI-Model`；不 push/不切分支 | 已执行 |

## 4. 验证命令

```bash
# 本仓门禁（约 5 秒）
bash scripts/check.sh

# 治理仓只读自检（约 20 秒；本轮结果见 audit/review-1213/AUDIT-RECEIPT.md）
cd /Users/wainshine/newAI/yiAgent
python3 scripts/project_selfcheck.py --project guangeti --json
python3 scripts/audit_projects.py --root /Users/wainshine/newAI --projects guangeti --no-write
python3 scripts/check_handover.py --root /Users/wainshine/newAI --projects guangeti

# 制品/字体复核（只读）
cd /Users/wainshine/newAI/guangeti
python3 scripts/13_qa.py --font build/GuanGeKai-Regular.ttf --real build/GuanGeKai-Real.ttf --work work --outdir /tmp/qa
python3 scripts/83_verify_ab_c.py
cd release && shasum -a 256 -c SHA256SUMS
```

| 验证项 | 命令 | 期望结果 | 上次结果 |
|---|---|---|---|
| 交接完整 | `check_handover.py --projects guangeti` | 不合格 0 | 2026-12-13 通过 |
| 本地门禁 | `bash scripts/check.sh` | 9 tests OK + TERMS OK + DOC NUMBERS OK | 2026-12-13 通过 |
| 自服务自检 | `project_selfcheck.py --project guangeti --json` | 仅 `check_secrets` 失败（`.env` P0）；其余 4 门 exit 0；dirty=false | 2026-12-13 FAIL（已知） |
| 文档健康 | `audit_projects.py --projects guangeti --no-write` | 问题 0（dirty=false） | 2026-12-13 通过 |
| 文档 claim | `check_claims.py --root .` | 错误 0 | 2026-12-13 通过 |
| 术语 | `97_check_terms.py` | `TERMS OK` | 2026-12-13 通过 |
| 数字台账 | `audit/tools/check_doc_numbers.py` | `DOC NUMBERS OK` | 2026-12-13 通过 |
| 制品/三线完整性 | `83_verify_ab_c.py`（默认只读） | `A/B INTACT` | 2026-12-13 通过 |
| 校验和 | `shasum -a 256 -c release*/SHA256SUMS` | A/B/C 全 OK | 2026-12-13 通过 |
| 字体 QA | `13_qa.py --font build/GuanGeKai-Regular.ttf` | `20992/20992`；`real-subset ... OK` | 2026-12-13 通过 |
| 断链 | `check_links.py --root .` | 活文档 0；42 处均在归档快照 | 2026-12-13 说明 |
| 提交门禁 | `git log -1 --format='%an%n%B'` | 作者 `yiAgent`；body 含问题ID、`AI-Harness`/`AI-Model` | 2026-12-13 通过 |

## 5. 下一步第一个动作

**动作**：把 `audit/review-1213/AUDIT-RECEIPT.md` 交治理仓抽检，并在外部系统轮换 `.env` 中的 key。

**为什么是它**：本轮整改已按 GIT-14 本地提交（未 push），除 `.env`（P0、业主侧）外其他门禁/证据均已通过；剩余动作是凭据轮换与治理侧复验。

**做完后的预期状态**：工作区 clean、`.env` 轮换完成、`project_selfcheck` 5/5 门禁 exit 0；治理侧在 `reports/CURRENT.md` 登记本轮自审结论（自审不替代 L2）。

**如果做不下去**：先跑第 4 节检查收集现状；把阻塞原因写回 `audit/review-1213/AUDIT-RECEIPT.md`，不擅自删除 `.env` 或重建字体。
