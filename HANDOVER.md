# guangeti 交接文档（HANDOVER）

> 文档ID：`GGT-HO-001`｜状态：生效｜归属：主会话｜生效：`2026-11-30`
> 更新：`2026-12-01`｜更新者：W2 整改会话（编码）｜session_type：编码/整改
> goal：完成 W2 扫描整改（`.env` 只读核对、TST-01 补测试/门禁、归档断链说明），不重建字体、不改业务数据
> known_gaps：`.env` 待业主外部轮换；W1 13 项部分完成仍待外部条件；治理仓 W2 验收未签
> audit-round：W2｜audit-baseline：`yiAgent/reports/w2-scan/prompts/guangeti.md`
> 关联：[README](README.md)、[project.md](project.md)、[CHANGELOG](CHANGELOG.md)、[AGENTS](AGENTS.md)

## 1. 状态快照

| 项 | 值 |
|---|---|
| 当前版本 | A `1.7.3` / B `1.2.5` / C `1.4.0`（唯一源：`VERSION`、`VERSION.B`、`VERSION.C`） |
| Git 分支 / HEAD | `main` / W2 基线 `fa7938a`；代码提交 `23339af`；本文件随 W2 回执提交，最终 HEAD 以 `git log -1` 为准 |
| 未提交改动 | **无**：owner 已用 `c2cef7a` 提交开工前 8+8 文件（按历史文档处理）；`git status --short` 为空 |
| 版本域 | 产品版本（三产品线同仓） |
| 最近一次验证 | `bash scripts/check.sh` → 9 tests OK + TERMS OK + DOC NUMBERS OK；`check_test_gate --run` exit 0；`audit_projects` 0 项；`83` A/B INTACT |
| 已知失败/报错 | `.env` 凭据待业主外部轮换（未跟踪/未入库）；W1 13 项部分完成待外部条件；P0-2 历史制品未重建；X-12 全量重生成未执行 |
| 后台任务 | 无 |
| 环境状态 | Python 3.14 + fontTools/numpy 可用；源 PDF 与 `data/base/` 字体已就位；不动 `data/vendor/zi2zi-JiT` |

**既有文件已由 owner 提交（历史文档，本会话未改）**：

```text
M .gitignore  docs/DATA-B.md  docs/DATA-C.md  docs/EXPERIMENTS-C.md
M docs/RELEASE-v1.2.5-B.md  scripts/51_segment_b.py  scripts/54_label_b.py  scripts/pageproc.py
?? audit/M2-PLAN-v3.md  audit/canonical-b-exposure-summary.json  audit/canonical-b-exposure.csv
?? docs/B-AFFECTED-CODEPOINTS.md  ops-b.toml  scripts/100_panel_jit_b.py
?? scripts/101_panel_jit_a.py  scripts/102_panel_lora600.py
```

**最近完成的事**（按时间倒序）：

1. W1 文档+代码整改已提交：`278a078` 治理入口、`47fd900` 口径/勘误、`e09e75b` 发布签核、`bd53c4b`+`88e2798` 回执、`b8e8582` C 线边界、`359d1ea` P0-2 代码修复、`ac53146` 门禁/扫描扩展。
2. P0-2 根因已修（fontbuild 归一 tuple）+ 13_qa 归一化 Real⊆Regular 断言（2,261/2,261 通过）；两历史 TTF 未重建。
3. 自审计发现并修复 F1–F4（109 expected rows、31 逐项输出、AGENTS 流程、DATA/PROJECT_STATE 旧表述），见 `audit/r01/SELF-AUDIT-2026-11-30.md`。
4. W2：新增 `tests/`（punct_set/atomic_jsonl 共 9 用例）与 `scripts/check.sh`，`check_test_gate --run` 通过，`audit_projects` 0 项；`.env` 只读核对为未跟踪/ignore/无历史，待业主轮换；W2 回执见 `audit/r02/AUDIT-RECEIPT.md`。
3. 只读复核 A/B/C 数据口径、M2-B 训练对象与 evaluator/test 污染，形成 `EVAL-CONTRACT`/D1/D2 计划草案（未写仓）。

## 2. 待办

| 优先级 | 事项 | 下一步动作（可直接执行） | 验收标准 | 阻塞/依赖 |
|---|---|---|---|---|
| P0 | X-11 Real/Regular 轮廓一致 | 所有者选定方案（①重发版 / ②最小修复+ERRATA / ③流程冻结）；本轮按③补文档，②进代码批 | 方案记录在 `audit/r01/AUDIT-RECEIPT.md`；代码批单独验收 | 所有者决策 |
| P0 | X-12 release-a 复现边界 | 文档写清“只复现字形子集、不重生成合成字”；代码批做单一生成驱动 | 文档条目 + 阻塞登记 | 需重跑全链，阻塞 |
| P0 | X-13 C 冻结门 | AGENTS 补 §5.1 原则/统计口径三查；`real_rejected.jsonl` 重建 | 文档条目 + 数据文件 | 数据文件属业务数据，阻塞 |
| P0 | X-14 C 发布旧数字 | 复核 `release-c.json` 与 RELEASE 文档；登记已消项证据 | 回执“已消项”行 | 无 |
| P1 | W2 TST-01/TST-14 | 已补 tests + scripts/check.sh；`bash scripts/check.sh` 通过 | `audit_projects` 0 项；`check_test_gate --run` exit 0 | 已完成（commit `23339af`） |
| P1 | 代码批剩余（X-12 全量重生成、X-21 原始原因码、X-32 的 51 脚、X-36 日志默认路径） | 主体已处理；剩余需重跑/生成链/脏文件 | 代码批 + 验收 | 业主确认 |
| P1 | 评估契约/评测器 v2/D1/D2 | 本轮不改代码；另立计划，等所有者确认边界 | 计划文档 | 所有者确认 |
| P0 | `.env` OpenAI 风格 key | 由业主在外部系统轮换；本仓不删除/不改文件 | 轮换记录由业主保存 | 业主 |
| P2 | 历史文档数字清理 | DATA/DATA-B/C、RELEASE 历史说明按 ERRATA 只追加 | 97 术语检查 | B/C 既有脏文件先由 owner 提交 |
| P3 | 工作区残留 | 已由 owner 提交 `c2cef7a`，tree clean | `git status --short` 为空 | 已完成 |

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
| 提交信息 | 本会话 | 治理仓 GIT-12 要求 type(scope)+中文 subject；显式 add | 每批一个 commit，body 带问题ID；不 push/不切分支 | 规避中 |

## 4. 验证命令

```bash
# 本仓门禁（W2）
bash scripts/check.sh

# 治理仓只读检查（约 20 秒）
cd /Users/wainshine/newAI/yiAgent
python3 scripts/audit_projects.py --projects guangeti --no-write --fail-on none
python3 scripts/check_handover.py --projects guangeti

# 本仓术语/数字检查（约 5 秒）
cd /Users/wainshine/newAI/guangeti
python3 scripts/97_check_terms.py
python3 audit/tools/check_doc_numbers.py
git diff --check
```

| 验证项 | 命令 | 期望结果 | 上次结果 |
|---|---|---|---|
| 交接完整 | `check_handover.py --projects guangeti` | 不合格 0 | 2026-12-01 通过 |
| 本地门禁 | `bash scripts/check.sh` | 9 tests OK + TERMS OK + DOC NUMBERS OK | 2026-12-01 通过 |
| 文档健康 | `audit_projects.py --no-write` | P2 仅 tests；P3 dirty | 2026-11-30 问题 2 |
| 术语 | `97_check_terms.py` | `TERMS OK` | 2026-11-30 通过 |
| 数字台账 | `audit/tools/check_doc_numbers.py` | `DOC NUMBERS OK` | 2026-11-30 通过 |
| 制品/三线完整性 | `83_verify_ab_c.py`（默认只读） | `A/B INTACT` | 2026-11-30 通过 |
| 校验和 | `shasum -a 256 build/*.ttf` | 与 `data/release-*.json` 一致 | 2026-11-15 记录 |

## 5. 下一步第一个动作

**动作**：把 `audit/r02/AUDIT-RECEIPT.md` 交给治理仓做 W2 ACCEPTANCE；同时请业主在外部系统轮换 `.env` 中的 key。

**为什么是它**：W2 审计项已清零（audit 0 / gate 0）；剩余动作是治理签收与业主侧凭据轮换，不需要仓库代码改动。

**做完后的预期状态**：W2 ACCEPTANCE 记录 `fa7938a→本回执` 的审计/gate 结果；`.env` 轮换完成后再谈 W2 全仓收口。

**如果做不下去**：先跑第 4 节检查收集现状；把阻塞原因写回 `audit/r02/AUDIT-RECEIPT.md`，不擅自删除 `.env` 或重建字体。
