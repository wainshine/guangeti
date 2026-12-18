# guangeti 文档地图

> 用途：回答“某类文档该放哪、谁维护、什么时候更新”。新文档先在本表登记再创建。
> 关联：[README](../README.md)、[project.md](../project.md)、[AGENTS.md](../AGENTS.md)、[HANDOVER.md](../HANDOVER.md)

## 1. 唯一位置约定

| 文档类型 | 唯一位置 | 维护者 | 更新时机 | 检查方式 |
|---|---|---|---|---|
| 项目说明书 | `README.md`（繁体，面向用户） | 主会话 | 能力、命令、目录变化 | `audit_projects.py` |
| 交接文档 | `HANDOVER.md` | 主会话 | 每次会话结束 | `check_handover.py` |
| 变更日志 | `CHANGELOG.md` | 主会话 | 每个可感知变化 | 人工/审计 |
| 决策记录 | `DECISIONS.md` | 主会话 | 每次架构取舍 | 审计抽查 |
| 对外契约 | `CONTRACTS.md` | 主会话 | 接口/格式/不变量变化 | 审计 |
| 规格 SSOT | `project.md` | 主会话 | 目标/架构/接口变化 | 审计 |
| 版本唯一源 | `VERSION`、`VERSION.B`、`VERSION.C` | 主会话 | 每次发版 | `audit_projects.py` |
| 规范/实验/发布说明 | `docs/*.md` | 各线会话 | 对应内容变化 | 97 术语检查 |
| 历史发布说明 | `docs/releases/` | 各线会话 | 只追加 | 人工 |
| 审计报告/回执 | `audit/`、治理仓 `reports/` | 审计会话/主会话 | 每轮审计/整改 | 只追加 |
| 中间产物/草稿 | `work*/`、临时目录（不入 git） | 各线会话 | 随时 | `.gitignore` 覆盖 |

## 2. 目录结构

```text
guangeti/
├── AGENTS.md / HANDOVER.md / README.md
├── CHANGELOG.md / CONTRACTS.md / DECISIONS.md / project.md
├── VERSION / VERSION.B / VERSION.C
├── docs/                  # 规范、数据、实验、发布说明
│   ├── README.md          # 本文件：文档地图
│   ├── DATA*.md           # 数据与校验和
│   ├── EXPERIMENTS*.md    # 实验记录
│   ├── PLAN-*.md          # 计划（多数为历史）
│   ├── RELEASE-*.md       # 发布说明
│   ├── AUDIT-*.md         # 历史审计
│   ├── ERRATA.md / GLOSSARY.md / CONVENTIONS.md / method.md
│   ├── images/            # 图（人工资产不要脚本覆盖）
│   └── releases/          # 历史版本说明归档
├── audit/                 # 审计、任务板、事实快照
├── scripts/               # 切字→发布全链脚本
├── build/ release*/       # 构建与发布产物（不入库）
└── work*/                 # 中间产物（不入库）
```

## 3. 命名规则

- 发布说明：`RELEASE-vX.Y.Z.md`（A）、`RELEASE-vX.Y.Z-B.md`、`RELEASE-vX.Y.Z-C.md`。
- 数据/实验：`DATA.md`、`DATA-B.md`、`DATA-C.md`、`EXPERIMENTS.md`、`EXPERIMENTS-B.md`、`EXPERIMENTS-C.md`。
- 计划：`PLAN-*.md`；已作废计划不删，原位保留并在文首标注。
- 审计：`AUDIT-YYYY-MM-DD*.md`；只追加，不改旧报告。
- 历史版本说明：`docs/releases/`；按版本命名，不搬运。

## 4. 活文档索引

| # | 文档 | 路径 | 状态 | 最后更新 | 说明 |
|---|---|---|---|---|---|
| 1 | 交接文档 | `HANDOVER.md` | 生效 | 2026-12-18 | 当前状态、待办、坑、下一步 |
| 2 | 变更日志 | `CHANGELOG.md` | 生效 | 2026-12-18 | 用户/下游可感知变化 |
| 3 | 对外契约 | `CONTRACTS.md` | 生效 | 2026-11-30 | 字体交付不变量 |
| 4 | 决策记录 | `DECISIONS.md` | 生效 | 2026-11-30 | 关键取舍 |
| 5 | 规格 SSOT | `project.md` | 生效 | 2026-11-30 | 目标/架构/接口指针 |
| 6 | 交接规则 | `AGENTS.md` | 生效 | 2026-12-18 | 硬约束、发布流程、常见坑 |
| 7 | 项目状态 | `docs/PROJECT_STATE.md` | 生效 | 2026-11-15 | A 线详细状态与审计方法 |
| 8 | 数据与许可 | `docs/DATA.md` | 生效 | 2026-12-13 | A 线数据、许可、校验和 |
| 9 | B 线数据 | `docs/DATA-B.md` | 生效 | 2026-11-15 | B 线数据与校验和 |
| 10 | C 线数据 | `docs/DATA-C.md` | 生效 | 2026-11-15 | C 线数据与校验和 |
| 11 | 实验记录 | `docs/EXPERIMENTS.md` | 生效 | 2026-11-14 | A 线 E1–E40 |
| 12 | B 线实验 | `docs/EXPERIMENTS-B.md` | 生效 | 2026-12-13 | B 线 GAN 实验 |
| 13 | C 线实验 | `docs/EXPERIMENTS-C.md` | 生效 | 2026-11-24 | C 线实验 |
| 14 | 术语 | `docs/GLOSSARY.md` | 生效 | 2026-11-14 | 命名/字集唯一口径 |
| 15 | 勘误 | `docs/ERRATA.md` | 生效 | 2026-11-14 | 历史更正，只追加 |
| 16 | 方法 | `docs/method.md` | 生效 | 2026-11-14 | 方法总述（面向读者） |
| 17 | 术语迁移方案 | `docs/CONVENTIONS.md` | 历史 | 2026-11-14 | 迁移计划，规范以 GLOSSARY 为准 |
| 18 | 发布说明 A | `docs/RELEASE-v1.7.3.md` | 生效 | 2026-11-15 | A v1.7.3 |
| 19 | 发布说明 B | `docs/RELEASE-v1.2.5-B.md` | 生效 | 2026-11-15 | B v1.2.5 |
| 20 | 发布说明 C | `docs/RELEASE-v1.4.0-C.md` | 生效（候选） | 2026-11-15 | C v1.4.0 候选 |
| 21 | 历史发布说明 | `docs/releases/*.md` | 历史 | 各版本日 | 归档，不改写 |
| 22 | 当前计划 | `docs/PLAN-v1.5.md` | 历史 | 2026-10-25 | 当前计划以 AGENTS 为准 |
| 23 | 作废计划 | `docs/PLAN-v1.4.md` 等 | 废弃 | 2026-10-28 | 文首已标注 |
| 24 | A 线审计 | `docs/AUDIT-2026-11-14.md` 等 | 历史 | 2026-11-14 | 只追加 |
| 25 | 运行规则 | `audit/OPERATING.md` | 生效 | 2026-12-14 | 主会话/协作规则 |
| 26 | 三线状态核查 | `audit/STATUS-2026-11-15.md` | 历史 | 2026-11-15 | 快照 |
| 27 | W1 派发单回执 | `audit/r01/AUDIT-RECEIPT.md` | 历史 | 2026-11-30 | 整改回执 |
| 28 | W2 扫描回执 | `audit/r02/AUDIT-RECEIPT.md` | 历史 | 2026-12-01 | 整改回执 |
| 29 | review-1213 自审回执 | `audit/review-1213/AUDIT-RECEIPT.md` | 历史 | 2026-12-14 | 上一轮自审（不替代 L2） |
| 30 | 项目 README | `README.md` / `README-B.md` / `README-C.md` | 生效 | 2026-12-18 | 用户入口（含测试/门禁声明） |
| 31 | B 线受影响码位 | `docs/B-AFFECTED-CODEPOINTS.md` | 草稿 | 2026-11-22 | 标签/码位风险清单 |
| 32 | M2 训练评价计划 | `audit/M2-PLAN-v3.md` | 草案 | 2026-11-20 | 评估契约/诊断计划输入 |
| 33 | 会话交接提示词 | `docs/PROMPT-SHIJI.md`、`docs/PROMPT-YONGLE.md` | 历史 | 2026-12-14 | 历史留档；2026-12-14 补现行 git 口径注记 |
| 34 | 历史发布说明（docs 根） | `docs/RELEASE-v1.7.1.md`、`docs/RELEASE-v1.2.4-B.md` 等 | 历史 | 各版本日 | 已发布版本说明，只追加不修改 |
| 35 | review-1214 自审回执 | `audit/review-1214/AUDIT-RECEIPT.md` | 历史 | 2026-12-14 | 上一轮自审（不替代 L2） |
| 36 | review-1218 自审回执 | `audit/review-1218/AUDIT-RECEIPT.md` | 生效 | 2026-12-18 | 本轮自审（不替代 L2） |

## 5. 新文档放哪

1. 先查第 1 节：属于已定义类型 → 放唯一位置，不新建目录。
2. 不属于任何类型 → 先在本表“待分类”登记，再问主会话；不自行发明目录。
3. 一次性分析 → 放 `work*/` 或临时目录；结论成熟后转成规范/报告。
4. 被取代的旧文档 → 原位保留并标注 `已归档/被某文档取代`；不删除。
5. 新增文档后：更新本表 + `CHANGELOG.md` + 相关交叉引用。

## 6. 待分类

当前无待分类文档。

## 7. 文档健康度

- 断链：`python3 ../yiAgent/scripts/check_links.py --root .`
- 文档/版本漂移：`python3 ../yiAgent/scripts/check_drift.py --projects guangeti`
- 交接检查：`python3 ../yiAgent/scripts/check_handover.py --projects guangeti`
- 术语检查：`python3 scripts/97_check_terms.py`
- 过期文档：每季度扫 `docs/*.md`，更新状态列。
