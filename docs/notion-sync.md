# GitHub ↔ Notion 同步说明

- **GitHub 是主数据源**：案例卡（YAML frontmatter + 正文）以仓库为准，便于版本管理和校验。
- **Notion 是阅读与筛选视图**：项目主页「全球 AI 辅助教学案例库」下的数据库「AI 辅助教学案例库」逐条对应仓库中的案例卡。

## Notion 位置

| 项目 | 地址 / ID |
|---|---|
| 项目主页「全球 AI 辅助教学案例库」 | https://app.notion.com/p/43e58c9276f781a08151c658664b8c2c （页面 ID `43e58c92-76f7-81a0-8151-c658664b8c2c`） |
| 数据库「AI 辅助教学案例库」 | https://app.notion.com/p/43e58c9276f7818c842efc4f632d8f82 （数据库 ID `43e58c92-76f7-818c-842e-fc4f632d8f82`） |
| 数据库的数据源 | `collection://43e58c92-76f7-8126-8658-000bdad6142d` |
| 数据库「候选线索池」 | https://app.notion.com/p/43e58c9276f781438575eae912a7d1de （数据库 ID `43e58c92-76f7-8143-8575-eae912a7d1de`） |
| 「候选线索池」的数据源 | `collection://43e58c92-76f7-81fc-9881-000bb2ef8f41` |

## 字段映射

| GitHub frontmatter | Notion 属性 | 说明 |
|---|---|---|
| `title` | 案例名称（标题） | |
| `id` | 编号 | **同步主键**，如 `ATC-001` |
| `perspective` | 视角 | 教 / 学 / 教与学 |
| `stage` | 学段 | K12 / 高校 / 终身学习 |
| `subject` | 学科 | |
| `country_region` | 国家/地区 | 新国家需先在 Notion 选项中添加 |
| `tools_models` | AI 工具/模型 | 列表用“、”连接 |
| `ai_role` | AI 角色特性 | 苏格拉底式导师 / 反馈与批改助手 / 备课与教学设计助手 / 助教与答疑分流 / 情景模拟与角色扮演 / 个性化练习与自学伴侣 / 课堂协作与探究脚手架 |
| `deployment_mode` | 落地形态 | 机构自建或定制系统 / 政府或学校平台内置 / 通用大模型+教师设计工作流 / 商业教育产品试点 |
| `evidence_level` | 证据严谨度 | 随机对照试验（RCT） / 准实验或对照评估 / 大规模运行数据分析 / 系统化课程实证报告 / 定性访谈与一线案例 |
| `time_window` | 实施时间 | |
| `location` | 地点 | 国家 + 城市/省州 + 机构 |
| `participants` | 参与人员 | |
| `scale_coverage` | 覆盖面 | |
| `reusability` | 可复用度 | |
| 文件相对路径 | GitHub 路径 | 如 `cases/k12/001-uk-eef-aila-lesson-planning-rct.md`；写入时用代码格式，避免 `.md` 被自动识别成链接 |
| `source_urls[0]` | 原始链接 | 首条原始出处；其余出处见页面正文“原始出处与核查记录” |
| `verified_date` | 收录日期 | |
| `status` | 状态 | 已收录 / 待复核 / 已更新 |
| `notion_page_id` | （Notion 页面 ID） | 同步后回填到案例卡，用于定位和去重 |
| `subject_area` | 学科大类 | v3 新增，单选，9 个取值见 SCHEMA.md |
| `language` / `source_language` | 实施语言 / 原文语言 | v3 新增；原文语言用于“非英语原始资料”配额 |
| `model_era` | 模型时代 | v3 新增，单选 |
| （计算）证据强度 | 证据强度 | v3 新增，数字 0–5，取 `data/cases.json` 的 `evidence_score`，不要手填 |
| `evidence_detail.sample_n` | 样本量 | v3 新增，数字 |
| `evidence_detail.implementer` | 实施者 | v3 新增，单选 |
| `evidence_detail.outcome_types` | 结果测量 | v3 新增，多选 |
| `evidence_detail.tested_without_ai` | 撤掉 AI 测过 | v3 新增，单选：是 / 否 / 不适用 / 出处未披露 |
| `evidence_detail.independent_evaluation` | 独立评估 | v3 新增，单选 |
| `practicality.cost_access` | 成本 | v3 新增，单选 |
| `practicality.resource_level` / `class_size` / `teacher_prep` | 资源要求 / 班级规模 / 教师准备量 | v3 新增 |
| `unesco_cft` | UNESCO 能力 | v3 新增，多选，15 个取值见 docs/frameworks/unesco-ai-cft.md |
| `followup.status` / `followup.last_checked` | 回访状态 / 上次回访 | v3 新增 |
| 正文 10 个小节 | 页面正文 | v3 起为 10 个小节（新增中英文教师速读卡，放在最前面）；页面顶部附编号、学段、视角、AI 角色特性、国家/地区和 GitHub 文件路径 |

> **v3 迁移状态（2026-12-23）**：上面标“v3 新增”的 17 个属性已在 Notion 数据库中建好，19 张案例卡已按 v3 全量重新同步（属性 + 含中英文教师速读卡的 10 个小节正文）。

## 同步流程（GitHub → Notion）

1. 新增或修改案例卡后运行 `python3 scripts/validate_cases.py --links --index`，确保通过。
2. 在 Notion 数据库中按“编号”查找：
   - 不存在：新建记录，写入上表属性，并把案例正文（含 10 个小节）写入页面正文。
   - 已存在：按 `notion_page_id` 或“编号”更新属性和正文。
3. 新建记录后，把 Notion 页面 ID 回填到案例卡的 `notion_page_id`，提交到 GitHub。
4. 若在 Notion 中修改了案例内容，需把改动同步回 GitHub 对应文件，再运行校验，保持 GitHub 为主。

同步可以由助手通过 Notion 连接器完成，也可以人工对照上表填写。仓库中不保存任何 Notion 或 GitHub 的密钥。

## 候选线索池（与正式案例库分开）

「候选线索池」存放自动采集和 Qwen 初筛得到的候选，**不是正式案例**。本地主数据为 `candidates/pool.jsonl`。

| Notion 属性 | pool.jsonl 字段 | 说明 |
|---|---|---|
| 标题 | `title` | 原标题 |
| 线索编号 | `candidate_id` | 同步主键 |
| 初筛分数 | `score` | Qwen 第二级 0–100 分 |
| 信源等级 | `source_tier` | S1 / S2 / S3 / S4 |
| 学段 | `stage` | K12 / 高校 / 终身学习 / 未知 |
| 视角 | `perspective` | 教 / 学 / 教与学 / 未知 |
| 国家/地区 | `country_region` | 标注“（作者机构）”表示按作者机构国家推断 |
| 结果方向 | `outcome_direction` | 正向 / 混合 / 负向或中性 / 未披露 |
| 来源渠道 | `source_id` | 映射为简短名称（OpenAlex、PaperDaily、ERIC 等） |
| 原始链接 | `url` | |
| 发现日期 | `discovered` | |
| 审核状态 | `review_status` | 待核实 / 已升级入库 / 已淘汰 / 已归档 |
| 一句话摘要 | `summary_zh` | |
| 证据强度 | `evidence_score` | v3 新增，0–5，按摘要估算 |
| 实施者 | `implementer` | v3 新增 |
| 撤掉 AI 测过 | `tested_without_ai` | v3 新增 |
| 期刊分档 | `venue_quality.venue_tier` | v3 新增：已收录 / 待人工核查 / 预印本/仓储 / 疑似劫持 / 未知 |
| 对应案例 | `case_id` | v3 新增：线索已写成案例卡时自动填写 |

同步规则：

1. 每次运行 `scripts/run_intake_pipeline.py` 后，从 `pool.jsonl` 取审核状态为“待核实”且分数最高的候选（如 ≥75 分的前 15 条）写入 Notion。
2. 按“线索编号”查找，已存在则更新，不存在则新建；不覆盖人工改过的“审核状态”。
3. 候选核实后升级为正式案例时，按上文流程写入正式数据库，并把线索的审核状态改为“已升级入库”；不合格的改为“已淘汰”。
