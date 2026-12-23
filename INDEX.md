# 案例索引

> 本文件由 `python3 scripts/export_index.py` 自动生成，请勿手工编辑。字段定义见 [SCHEMA.md](SCHEMA.md)。English version: [INDEX.en.md](INDEX.en.md)。

- 案例总数：**19**（随机对照试验 9 条）；模式页 **6** 个
- 学段分布：K12 5、高校 11、终身学习 3
- 覆盖国家/地区：**14** 个（中国 3、土耳其 1、尼日利亚 1、德国 1、新加坡 1、日本 1、智利 1、泰国 1、澳大利亚 1、美国 3、英国 1、荷兰 1、菲律宾 1、跨国（146 个国家） 1、韩国 1）
- 用免费工具即可复现：9 条；待复核：3 条
- **证据强度**（0–5，●越多越可靠）是编者的启发式评分，算法见 [SCHEMA.md 第 5 节](SCHEMA.md#5-证据强度05编者启发式评分)。

## 教学模式（跨案例综合）

| 编号 | 模式 | 证据强度 | 支撑案例 | 反例或限制 |
|---|---|---|---|---|
| [P01](patterns/P01-teach-usage-not-just-access.md) | 教会用法，而不只是给工具 | 中等 | [ATC-018](cases/higher-ed/018-cl-uai-econometrics-gpt-guidance-rcts.md)、[ATC-008](cases/k12/008-ng-edo-ai-afterschool-english-rct.md)、[ATC-019](cases/higher-ed/019-th-sut-pharmacology-voluntary-chatbot-quasi-exp.md)、[ATC-013](cases/lifelong/013-global-stanford-code-in-place-gpt4-rct.md)、[ATC-001](cases/k12/001-uk-eef-aila-lesson-planning-rct.md) | [ATC-005](cases/lifelong/005-us-self-directed-language-learning-chatgpt.md) |
| [P02](patterns/P02-guardrailed-tutor-hints-not-answers.md) | 护栏导师：给提示，不给答案 | 较强 | [ATC-007](cases/k12/007-tr-high-school-math-gpt-tutor-guardrails-rct.md)、[ATC-003](cases/higher-ed/003-us-harvard-ps2-ai-tutor-rct.md)、[ATC-012](cases/higher-ed/012-nl-graduate-programming-llm-substitutive-use.md)、[ATC-006](cases/lifelong/006-us-cs50-duck-ai-teaching-assistant.md)、[ATC-002](cases/k12/002-sg-northoaks-primary-sls-ai-assistants.md) | — |
| [P03](patterns/P03-simulation-plus-structured-feedback.md) | AI 模拟练习要配上结构化反馈 | 初步 | [ATC-011](cases/higher-ed/011-de-munster-llm-patient-simulation-feedback-rct.md)、[ATC-010](cases/higher-ed/010-cn-anhui-medical-gpt-history-taking-rct.md) | — |
| [P04](patterns/P04-ai-drafts-teacher-localizes.md) | AI 出初稿，教师做本土化与把关 | 中等 | [ATC-001](cases/k12/001-uk-eef-aila-lesson-planning-rct.md)、[ATC-017](cases/higher-ed/017-ph-preservice-filipino-lesson-plan-experiment.md)、[ATC-015](cases/higher-ed/015-kr-pusan-5e-earth-science-lesson-planning.md)、[ATC-014](cases/k12/014-jp-nagaoka-llm-tts-lesson-video-system.md)、[ATC-016](cases/higher-ed/016-cn-music-teacher-education-genai-lesson-planning.md) | — |
| [P05](patterns/P05-test-without-ai.md) | 撤掉 AI 再测一次 | 较强 | [ATC-007](cases/k12/007-tr-high-school-math-gpt-tutor-guardrails-rct.md)、[ATC-012](cases/higher-ed/012-nl-graduate-programming-llm-substitutive-use.md)、[ATC-003](cases/higher-ed/003-us-harvard-ps2-ai-tutor-rct.md)、[ATC-008](cases/k12/008-ng-edo-ai-afterschool-english-rct.md)、[ATC-019](cases/higher-ed/019-th-sut-pharmacology-voluntary-chatbot-quasi-exp.md) | [ATC-009](cases/higher-ed/009-cn-tsinghua-maic-multi-agent-classroom.md)、[ATC-014](cases/k12/014-jp-nagaoka-llm-tts-lesson-video-system.md)、[ATC-005](cases/lifelong/005-us-self-directed-language-learning-chatgpt.md) |
| [P06](patterns/P06-chat-logs-as-learning-data.md) | 把 AI 对话记录当作学情数据 | 初步 | [ATC-004](cases/higher-ed/004-au-sydney-biology-cogniti-agents.md)、[ATC-006](cases/lifelong/006-us-cs50-duck-ai-teaching-assistant.md)、[ATC-009](cases/higher-ed/009-cn-tsinghua-maic-multi-agent-classroom.md)、[ATC-019](cases/higher-ed/019-th-sut-pharmacology-voluntary-chatbot-quasi-exp.md)、[ATC-007](cases/k12/007-tr-high-school-math-gpt-tutor-guardrails-rct.md)、[ATC-002](cases/k12/002-sg-northoaks-primary-sls-ai-assistants.md) | — |

证据冲突与研究空白见 [patterns/open-questions.md](patterns/open-questions.md)。

## 快速筛选

| 条件 | 数量 | 案例 |
|---|---|---|
| 用免费工具即可复现 | 9 | [ATC-001](cases/k12/001-uk-eef-aila-lesson-planning-rct.md)、[ATC-005](cases/lifelong/005-us-self-directed-language-learning-chatgpt.md)、[ATC-008](cases/k12/008-ng-edo-ai-afterschool-english-rct.md)、[ATC-011](cases/higher-ed/011-de-munster-llm-patient-simulation-feedback-rct.md)、[ATC-012](cases/higher-ed/012-nl-graduate-programming-llm-substitutive-use.md)、[ATC-015](cases/higher-ed/015-kr-pusan-5e-earth-science-lesson-planning.md)、[ATC-017](cases/higher-ed/017-ph-preservice-filipino-lesson-plan-experiment.md)、[ATC-018](cases/higher-ed/018-cl-uai-econometrics-gpt-guidance-rcts.md)、[ATC-019](cases/higher-ed/019-th-sut-pharmacology-voluntary-chatbot-quasi-exp.md) |
| 证据强度 ≥ 4 | 8 | [ATC-001](cases/k12/001-uk-eef-aila-lesson-planning-rct.md)、[ATC-003](cases/higher-ed/003-us-harvard-ps2-ai-tutor-rct.md)、[ATC-007](cases/k12/007-tr-high-school-math-gpt-tutor-guardrails-rct.md)、[ATC-008](cases/k12/008-ng-edo-ai-afterschool-english-rct.md)、[ATC-010](cases/higher-ed/010-cn-anhui-medical-gpt-history-taking-rct.md)、[ATC-012](cases/higher-ed/012-nl-graduate-programming-llm-substitutive-use.md)、[ATC-013](cases/lifelong/013-global-stanford-code-in-place-gpt4-rct.md)、[ATC-018](cases/higher-ed/018-cl-uai-econometrics-gpt-guidance-rcts.md) |
| 在不能用 AI 的条件下测过学习效果 | 7 | [ATC-003](cases/higher-ed/003-us-harvard-ps2-ai-tutor-rct.md)、[ATC-007](cases/k12/007-tr-high-school-math-gpt-tutor-guardrails-rct.md)、[ATC-008](cases/k12/008-ng-edo-ai-afterschool-english-rct.md)、[ATC-010](cases/higher-ed/010-cn-anhui-medical-gpt-history-taking-rct.md)、[ATC-012](cases/higher-ed/012-nl-graduate-programming-llm-substitutive-use.md)、[ATC-018](cases/higher-ed/018-cl-uai-econometrics-gpt-guidance-rcts.md)、[ATC-019](cases/higher-ed/019-th-sut-pharmacology-voluntary-chatbot-quasi-exp.md) |
| 由任课教师实施（含研究团队设计、教师实施） | 4 | [ATC-001](cases/k12/001-uk-eef-aila-lesson-planning-rct.md)、[ATC-002](cases/k12/002-sg-northoaks-primary-sls-ai-assistants.md)、[ATC-004](cases/higher-ed/004-au-sydney-biology-cogniti-agents.md)、[ATC-008](cases/k12/008-ng-edo-ai-afterschool-english-rct.md) |
| 教师准备量低 | 6 | [ATC-001](cases/k12/001-uk-eef-aila-lesson-planning-rct.md)、[ATC-005](cases/lifelong/005-us-self-directed-language-learning-chatgpt.md)、[ATC-012](cases/higher-ed/012-nl-graduate-programming-llm-substitutive-use.md)、[ATC-015](cases/higher-ed/015-kr-pusan-5e-earth-science-lesson-planning.md)、[ATC-017](cases/higher-ed/017-ph-preservice-filipino-lesson-plan-experiment.md)、[ATC-018](cases/higher-ed/018-cl-uai-econometrics-gpt-guidance-rcts.md) |

## 多维交叉表

### 学段 × AI 角色特性

| 学段 | 苏格拉底式导师 | 反馈与批改助手 | 备课与教学设计助手 | 助教与答疑分流 | 情景模拟与角色扮演 | 个性化练习与自学伴侣 | 课堂协作与探究脚手架 | 合计 |
|---|---|---|---|---|---|---|---|---|
| K12 | 2 | 0 | 2 | 0 | 0 | 1 | 0 | 5 |
| 高校 | 2 | 1 | 3 | 0 | 2 | 2 | 1 | 11 |
| 终身学习 | 0 | 0 | 0 | 1 | 0 | 2 | 0 | 3 |
| **合计** | **4** | **1** | **5** | **1** | **2** | **5** | **1** | **19** |

### 学段 × 研究设计

| 学段 | 随机对照试验（RCT） | 准实验或对照评估 | 大规模运行数据分析 | 系统化课程实证报告 | 定性访谈与一线案例 | 合计 |
|---|---|---|---|---|---|---|
| K12 | 3 | 1 | 0 | 0 | 1 | 5 |
| 高校 | 5 | 2 | 0 | 3 | 1 | 11 |
| 终身学习 | 1 | 0 | 1 | 0 | 1 | 3 |
| **合计** | **9** | **3** | **1** | **3** | **3** | **19** |

### 学段 × 教/学视角

| 学段 | 教 | 学 | 教与学 | 合计 |
|---|---|---|---|---|
| K12 | 2 | 1 | 2 | 5 |
| 高校 | 3 | 4 | 4 | 11 |
| 终身学习 | 0 | 2 | 1 | 3 |
| **合计** | **5** | **7** | **7** | **19** |

### 学段 × 标准化学科

| 学段 | 数学 | 自然科学 | 计算机与编程 | 医学与健康 | 语言与读写 | 社会科学与经管 | 艺术 | 教师教育 | 跨学科或通用 | 合计 |
|---|---|---|---|---|---|---|---|---|---|---|
| K12 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 3 | 5 |
| 高校 | 0 | 2 | 1 | 3 | 0 | 1 | 0 | 3 | 1 | 11 |
| 终身学习 | 0 | 0 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 3 |
| **合计** | **1** | **2** | **3** | **3** | **2** | **1** | **0** | **3** | **4** | **19** |

## 按 AI 角色特性分类

| 类别 | 数量 | 案例 |
|---|---|---|
| 苏格拉底式导师 | 4 | [ATC-002](cases/k12/002-sg-northoaks-primary-sls-ai-assistants.md)、[ATC-003](cases/higher-ed/003-us-harvard-ps2-ai-tutor-rct.md)、[ATC-007](cases/k12/007-tr-high-school-math-gpt-tutor-guardrails-rct.md)、[ATC-018](cases/higher-ed/018-cl-uai-econometrics-gpt-guidance-rcts.md) |
| 反馈与批改助手 | 1 | [ATC-004](cases/higher-ed/004-au-sydney-biology-cogniti-agents.md) |
| 备课与教学设计助手 | 5 | [ATC-001](cases/k12/001-uk-eef-aila-lesson-planning-rct.md)、[ATC-014](cases/k12/014-jp-nagaoka-llm-tts-lesson-video-system.md)、[ATC-015](cases/higher-ed/015-kr-pusan-5e-earth-science-lesson-planning.md)、[ATC-016](cases/higher-ed/016-cn-music-teacher-education-genai-lesson-planning.md)、[ATC-017](cases/higher-ed/017-ph-preservice-filipino-lesson-plan-experiment.md) |
| 助教与答疑分流 | 1 | [ATC-006](cases/lifelong/006-us-cs50-duck-ai-teaching-assistant.md) |
| 情景模拟与角色扮演 | 2 | [ATC-010](cases/higher-ed/010-cn-anhui-medical-gpt-history-taking-rct.md)、[ATC-011](cases/higher-ed/011-de-munster-llm-patient-simulation-feedback-rct.md) |
| 个性化练习与自学伴侣 | 5 | [ATC-005](cases/lifelong/005-us-self-directed-language-learning-chatgpt.md)、[ATC-008](cases/k12/008-ng-edo-ai-afterschool-english-rct.md)、[ATC-012](cases/higher-ed/012-nl-graduate-programming-llm-substitutive-use.md)、[ATC-013](cases/lifelong/013-global-stanford-code-in-place-gpt4-rct.md)、[ATC-019](cases/higher-ed/019-th-sut-pharmacology-voluntary-chatbot-quasi-exp.md) |
| 课堂协作与探究脚手架 | 1 | [ATC-009](cases/higher-ed/009-cn-tsinghua-maic-multi-agent-classroom.md) |

## 按标准化学科分类

| 类别 | 数量 | 案例 |
|---|---|---|
| 数学 | 1 | [ATC-007](cases/k12/007-tr-high-school-math-gpt-tutor-guardrails-rct.md) |
| 自然科学 | 2 | [ATC-003](cases/higher-ed/003-us-harvard-ps2-ai-tutor-rct.md)、[ATC-004](cases/higher-ed/004-au-sydney-biology-cogniti-agents.md) |
| 计算机与编程 | 3 | [ATC-006](cases/lifelong/006-us-cs50-duck-ai-teaching-assistant.md)、[ATC-012](cases/higher-ed/012-nl-graduate-programming-llm-substitutive-use.md)、[ATC-013](cases/lifelong/013-global-stanford-code-in-place-gpt4-rct.md) |
| 医学与健康 | 3 | [ATC-010](cases/higher-ed/010-cn-anhui-medical-gpt-history-taking-rct.md)、[ATC-011](cases/higher-ed/011-de-munster-llm-patient-simulation-feedback-rct.md)、[ATC-019](cases/higher-ed/019-th-sut-pharmacology-voluntary-chatbot-quasi-exp.md) |
| 语言与读写 | 2 | [ATC-005](cases/lifelong/005-us-self-directed-language-learning-chatgpt.md)、[ATC-008](cases/k12/008-ng-edo-ai-afterschool-english-rct.md) |
| 社会科学与经管 | 1 | [ATC-018](cases/higher-ed/018-cl-uai-econometrics-gpt-guidance-rcts.md) |
| 教师教育 | 3 | [ATC-015](cases/higher-ed/015-kr-pusan-5e-earth-science-lesson-planning.md)、[ATC-016](cases/higher-ed/016-cn-music-teacher-education-genai-lesson-planning.md)、[ATC-017](cases/higher-ed/017-ph-preservice-filipino-lesson-plan-experiment.md) |
| 跨学科或通用 | 4 | [ATC-001](cases/k12/001-uk-eef-aila-lesson-planning-rct.md)、[ATC-002](cases/k12/002-sg-northoaks-primary-sls-ai-assistants.md)、[ATC-009](cases/higher-ed/009-cn-tsinghua-maic-multi-agent-classroom.md)、[ATC-014](cases/k12/014-jp-nagaoka-llm-tts-lesson-video-system.md) |

## 按研究设计分类

| 类别 | 数量 | 案例 |
|---|---|---|
| 随机对照试验（RCT） | 9 | [ATC-001](cases/k12/001-uk-eef-aila-lesson-planning-rct.md)、[ATC-003](cases/higher-ed/003-us-harvard-ps2-ai-tutor-rct.md)、[ATC-007](cases/k12/007-tr-high-school-math-gpt-tutor-guardrails-rct.md)、[ATC-008](cases/k12/008-ng-edo-ai-afterschool-english-rct.md)、[ATC-010](cases/higher-ed/010-cn-anhui-medical-gpt-history-taking-rct.md)、[ATC-011](cases/higher-ed/011-de-munster-llm-patient-simulation-feedback-rct.md)、[ATC-013](cases/lifelong/013-global-stanford-code-in-place-gpt4-rct.md)、[ATC-017](cases/higher-ed/017-ph-preservice-filipino-lesson-plan-experiment.md)、[ATC-018](cases/higher-ed/018-cl-uai-econometrics-gpt-guidance-rcts.md) |
| 准实验或对照评估 | 3 | [ATC-012](cases/higher-ed/012-nl-graduate-programming-llm-substitutive-use.md)、[ATC-014](cases/k12/014-jp-nagaoka-llm-tts-lesson-video-system.md)、[ATC-019](cases/higher-ed/019-th-sut-pharmacology-voluntary-chatbot-quasi-exp.md) |
| 大规模运行数据分析 | 1 | [ATC-006](cases/lifelong/006-us-cs50-duck-ai-teaching-assistant.md) |
| 系统化课程实证报告 | 3 | [ATC-004](cases/higher-ed/004-au-sydney-biology-cogniti-agents.md)、[ATC-009](cases/higher-ed/009-cn-tsinghua-maic-multi-agent-classroom.md)、[ATC-016](cases/higher-ed/016-cn-music-teacher-education-genai-lesson-planning.md) |
| 定性访谈与一线案例 | 3 | [ATC-002](cases/k12/002-sg-northoaks-primary-sls-ai-assistants.md)、[ATC-005](cases/lifelong/005-us-self-directed-language-learning-chatgpt.md)、[ATC-015](cases/higher-ed/015-kr-pusan-5e-earth-science-lesson-planning.md) |

## 按落地形态分类

| 类别 | 数量 | 案例 |
|---|---|---|
| 机构自建或定制系统 | 11 | [ATC-001](cases/k12/001-uk-eef-aila-lesson-planning-rct.md)、[ATC-003](cases/higher-ed/003-us-harvard-ps2-ai-tutor-rct.md)、[ATC-004](cases/higher-ed/004-au-sydney-biology-cogniti-agents.md)、[ATC-006](cases/lifelong/006-us-cs50-duck-ai-teaching-assistant.md)、[ATC-007](cases/k12/007-tr-high-school-math-gpt-tutor-guardrails-rct.md)、[ATC-009](cases/higher-ed/009-cn-tsinghua-maic-multi-agent-classroom.md)、[ATC-010](cases/higher-ed/010-cn-anhui-medical-gpt-history-taking-rct.md)、[ATC-013](cases/lifelong/013-global-stanford-code-in-place-gpt4-rct.md)、[ATC-014](cases/k12/014-jp-nagaoka-llm-tts-lesson-video-system.md)、[ATC-018](cases/higher-ed/018-cl-uai-econometrics-gpt-guidance-rcts.md)、[ATC-019](cases/higher-ed/019-th-sut-pharmacology-voluntary-chatbot-quasi-exp.md) |
| 政府或学校平台内置 | 1 | [ATC-002](cases/k12/002-sg-northoaks-primary-sls-ai-assistants.md) |
| 通用大模型+教师设计工作流 | 6 | [ATC-005](cases/lifelong/005-us-self-directed-language-learning-chatgpt.md)、[ATC-008](cases/k12/008-ng-edo-ai-afterschool-english-rct.md)、[ATC-011](cases/higher-ed/011-de-munster-llm-patient-simulation-feedback-rct.md)、[ATC-012](cases/higher-ed/012-nl-graduate-programming-llm-substitutive-use.md)、[ATC-015](cases/higher-ed/015-kr-pusan-5e-earth-science-lesson-planning.md)、[ATC-017](cases/higher-ed/017-ph-preservice-filipino-lesson-plan-experiment.md) |
| 商业教育产品试点 | 1 | [ATC-016](cases/higher-ed/016-cn-music-teacher-education-genai-lesson-planning.md) |

## 按教/学视角分类

| 类别 | 数量 | 案例 |
|---|---|---|
| 教 | 5 | [ATC-001](cases/k12/001-uk-eef-aila-lesson-planning-rct.md)、[ATC-014](cases/k12/014-jp-nagaoka-llm-tts-lesson-video-system.md)、[ATC-015](cases/higher-ed/015-kr-pusan-5e-earth-science-lesson-planning.md)、[ATC-016](cases/higher-ed/016-cn-music-teacher-education-genai-lesson-planning.md)、[ATC-017](cases/higher-ed/017-ph-preservice-filipino-lesson-plan-experiment.md) |
| 学 | 7 | [ATC-003](cases/higher-ed/003-us-harvard-ps2-ai-tutor-rct.md)、[ATC-005](cases/lifelong/005-us-self-directed-language-learning-chatgpt.md)、[ATC-007](cases/k12/007-tr-high-school-math-gpt-tutor-guardrails-rct.md)、[ATC-011](cases/higher-ed/011-de-munster-llm-patient-simulation-feedback-rct.md)、[ATC-012](cases/higher-ed/012-nl-graduate-programming-llm-substitutive-use.md)、[ATC-013](cases/lifelong/013-global-stanford-code-in-place-gpt4-rct.md)、[ATC-019](cases/higher-ed/019-th-sut-pharmacology-voluntary-chatbot-quasi-exp.md) |
| 教与学 | 7 | [ATC-002](cases/k12/002-sg-northoaks-primary-sls-ai-assistants.md)、[ATC-004](cases/higher-ed/004-au-sydney-biology-cogniti-agents.md)、[ATC-006](cases/lifelong/006-us-cs50-duck-ai-teaching-assistant.md)、[ATC-008](cases/k12/008-ng-edo-ai-afterschool-english-rct.md)、[ATC-009](cases/higher-ed/009-cn-tsinghua-maic-multi-agent-classroom.md)、[ATC-010](cases/higher-ed/010-cn-anhui-medical-gpt-history-taking-rct.md)、[ATC-018](cases/higher-ed/018-cl-uai-econometrics-gpt-guidance-rcts.md) |

## 按学段分类：K12（5）

| 编号 | 标题 | 视角 | 学科 | 研究设计 | 证据强度 | 免费可复现 | 国家/地区 | 实施时间 | 覆盖面 |
|---|---|---|---|---|---|---|---|---|---|
| [ATC-001](cases/k12/001-uk-eef-aila-lesson-planning-rct.md) | 英国 Oak National Academy 的 AI 备课助手 Aila：EEF 随机对照试验显示小学教师备课时间减少约四分之一，但使用意愿参差 | 教 | 跨学科或通用 | 随机对照试验（RCT） | 5 | 是 | 英国 | 2025 年秋季学期，持续 10 周；评估结果于 2026-10-06 发布 | 464 名教师、108 所学校，为期 10 周 |
| [ATC-002](cases/k12/002-sg-northoaks-primary-sls-ai-assistants.md) | 新加坡 Northoaks Primary School 在 SLS 中使用学习助手与批注反馈助手：在教师引导下让小学生有辨别地使用 AI | 教与学 | 跨学科或通用 | 定性访谈与一线案例 | 0 | 否 | 新加坡 | 出处未披露具体实施学期；报道发布于 2026-07-10 | 1 所小学的课堂实践；参与学生人数、班级数出处未披露 |
| [ATC-007](cases/k12/007-tr-high-school-math-gpt-tutor-guardrails-rct.md) | 土耳其高中数学课堂 GPT-4 导师随机对照试验：无护栏的 GPT Base 让练习成绩提高 48%，但撤掉 AI 后的考试成绩比对照组低 17%；带护栏的 GPT Tutor 基本消除了这一下降 | 学 | 数学 | 随机对照试验（RCT） | 5 | 否 | 土耳其 | 2023–2024 学年秋季学期；论文 2025-06-25 在线发表于 PNAS | 约 50 个班级、近 1,000 名学生；4 次 90 分钟实验课；共 57 道练习题 |
| [ATC-008](cases/k12/008-ng-edo-ai-afterschool-english-rct.md) | 尼日利亚埃多州高中生 AI 课后英语辅导随机对照试验：教师引导下用 Microsoft Copilot（GPT-4）六周，综合评估成绩提高 0.31 个标准差 | 教与学 | 语言与读写 | 随机对照试验（RCT） | 5 | 是 | 尼日利亚 | 2024 年 6–7 月，为期 6 周；工作论文 2025 年 5 月发布 | 9 所公立学校；随机分配处理组 657 人、对照组 671 人；最终分析样本 759 人（处理组 422、对照组 337）；12 次 90 分钟课后课，学生平均出勤率 72% |
| [ATC-014](cases/k12/014-jp-nagaoka-llm-tts-lesson-video-system.md) | 日本长冈技术科学大学半自动 AI 课程视频生成系统：245 名高中生自评显示 TTS 讲授不逊于教师录音，教师审核在交付前拦截 AI 算例矛盾 | 教 | 跨学科或通用 | 准实验或对照评估 | 3 | 否 | 日本 | 2025 年 5 月 21 日、6 月 25 日、7 月 23 日（三节视频课）；论文于 2026-11-23 发表于 IEEE Access | 1 所县立高中、245 名高一学生依次体验 3 种视频课形态；单人 TTS 问卷回收 229 份、对话 TTS 问卷回收 206 份、三形态同批回溯对比 N≤183 |

## 按学段分类：高校（11）

| 编号 | 标题 | 视角 | 学科 | 研究设计 | 证据强度 | 免费可复现 | 国家/地区 | 实施时间 | 覆盖面 |
|---|---|---|---|---|---|---|---|---|---|
| [ATC-003](cases/higher-ed/003-us-harvard-ps2-ai-tutor-rct.md) | 哈佛大学 PS2 物理课 AI 导师随机交叉试验：按教学最佳实践设计的 AI 导师让学生学得更多、用时更少 | 学 | 自然科学 | 随机对照试验（RCT） | 5 | 否 | 美国 | 2023 年秋季学期第 9、10 周；论文发表于 2025 年 | 课程共 233 名学生，194 名符合纳入条件；两周、两个主题（表面张力、流体流动） |
| [ATC-004](cases/higher-ed/004-au-sydney-biology-cogniti-agents.md) | 悉尼大学一年级生物课的三个 Cogniti 定制 AI 助手：苏格拉底式辅导与提交前写作反馈 | 教与学 | 自然科学 | 系统化课程实证报告 | 2 | 否 | 澳大利亚 | 2024 年（具体学期出处未披露）；实践文章发布于 2025-02-25 | 约 1,500 名学生；三个智能体合计数千次对话，其中 Scientific Writing Assistant 1,500 次对话、720 名独立用户 |
| [ATC-009](cases/higher-ed/009-cn-tsinghua-maic-multi-agent-classroom.md) | 清华大学 MAIC 多智能体课堂：AI 教师、AI 助教与 AI 学伴共同授课，500 多名学生三个多月的教学实践与行为分析 | 教与学 | 跨学科或通用 | 系统化课程实证报告 | 2 | 否 | 中国 | 论文发布于 2024-09-05；教学实践持续三个多月，具体学期出处未披露 | 2 门课程、500 多名学生、超过 100,000 条学习行为记录；三个多月的教学实践 |
| [ATC-010](cases/higher-ed/010-cn-anhui-medical-gpt-history-taking-rct.md) | 安徽医科大学五年级医学生用定制 GPT 模拟病人进行问诊训练：随机对照试验显示训练后结构化临床考核成绩显著高于教师扮演病人的传统角色扮演组 | 教与学 | 医学与健康 | 随机对照试验（RCT） | 4 | 否 | 中国 | 定制 GPT 于 2024 年 10 月开发；训练为每周 3 次、连续 4 周，具体实施日期出处未披露；论文 2025-07-10 发表 | 56 名学生，GPT 组与对照组各 28 名；每周 3 次、每次 30 分钟、连续 4 周 |
| [ATC-011](cases/higher-ed/011-de-munster-llm-patient-simulation-feedback-rct.md) | 德国明斯特大学医学 LLM 模拟病人问诊与结构化反馈随机对照试验：在 AI 病人对话之外加入 AI 反馈，学生临床决策表现显著提高 | 学 | 医学与健康 | 随机对照试验（RCT） | 3 | 是 | 德国 | 2023/2024 冬季学期；2023 年 11 月至 2024 年 2 月招募；论文 2024-11-28 发表 | 最终样本 21 名医学生（平均年龄 22.10 岁，平均第 4 学期，女性 14 名）；反馈组 10 名、对照组 11 名；每人 4 个病例，每个病例 6 分钟 |
| [ATC-012](cases/higher-ed/012-nl-graduate-programming-llm-substitutive-use.md) | 荷兰高校研究生编程课现场研究与德国实验室实验：让 ChatGPT 代写解答的“替代式使用”与请求讲解的“补充式使用”对学习的影响不同 | 学 | 计算机与编程 | 准实验或对照评估 | 4 | 是 | 荷兰 | 现场研究为 2023 年春季；实验室实验于 2024 年 6 月进行；论文 v2 发布于 2025-03-08 | 现场研究：信息系统课程 56 名学生、商业分析课程 57 名学生，共 6,594 个有效“学生—题目”观测；实验室实验 2 招募 108 人、分析 107 人，实验 3 分析 69 人 |
| [ATC-015](cases/higher-ed/015-kr-pusan-5e-earth-science-lesson-planning.md) | 韩国职前地球科学教师将 ChatGPT 嵌入 5E 探究式教案设计：导入与拓展环节启发最强，探索与解释环节须教师本土化改写 | 教 | 教师教育 | 定性访谈与一线案例 | 0 | 是 | 韩国 | 持续 4 周的 5E 教案设计工作坊（具体实施年份与月份出处未披露）；论文于 2025-06-26 发表于 Education Sciences | 8 名职前教师、4 周工作坊，三角互证教案成品、ChatGPT 对话日志、反思日记与访谈记录 |
| [ATC-016](cases/higher-ed/016-cn-music-teacher-education-genai-lesson-planning.md) | 中国高校音乐师范生 6 周 GenAI 备课实证：整合 AI 学科教学知识增幅最大（dz=0.902），但 12 份小组教案在“负责任 AI 护栏”得分最低 | 教 | 教师教育 | 系统化课程实证报告 | 1 | 否 | 中国 | 2024–2025 学年秋季学期，持续 6 周（每周 1 次、每次 1 小时）；论文发表于 Frontiers in Psychology（2026） | 59 名职前音乐教师、6 周课程干预、12 份小组 5E 音乐教案产出（每组 4–5 人）、15 份深度访谈 |
| [ATC-017](cases/higher-ed/017-ph-preservice-filipino-lesson-plan-experiment.md) | 菲律宾西北萨马州立大学职前教师教案编写随机对照实验：ChatGPT 显著提升教案结构与内容深度，但人类独立备课在创造力上反胜一筹 | 教 | 教师教育 | 随机对照试验（RCT） | 3 | 是 | 菲律宾 | 具体实施年月出处未披露（论文于 2025-08-08 投稿、2025-11-13 录用，2026 年发表于 Journal of Digital Educational Technology） | 16 名职前教师随机分为 ChatGPT 组（n=8）与无 AI 对照组（n=8），同题限时独立编写教案并由 3 名专家盲评 |
| [ATC-018](cases/higher-ed/018-cl-uai-econometrics-gpt-guidance-rcts.md) | 智利阿道夫·伊瓦涅斯大学计量经济学课程两项随机对照试验：只鼓励用课程定制 AI 零提分，教授“导师式用法”使期末成绩提升 0.21 SD、及格率增 12 个百分点 | 教与学 | 社会科学与经管 | 随机对照试验（RCT） | 5 | 是 | 智利 | 2025 年第二学期（2025 年 8 月至 12 月；RCT 1 于 9 月底期中前实施，RCT 2 于 11 月底期末前实施）；IZA 工作论文于 2026 年 3 月发布 | 7 个平行教学班（每班 40–50 人），约 300 余名学生；分析样本 RCT 1 为 303 人（约占选课人数 80%）、RCT 2 为 289 人（约占 75%） |
| [ATC-019](cases/higher-ed/019-th-sut-pharmacology-voluntary-chatbot-quasi-exp.md) | 泰国苏兰拉里理工大学药理学自愿 AI 聊天机器人准实验：缺乏结构化教学支持导致 44.4% 学生零使用，成绩无差异且对照组投入度更高 | 学 | 医学与健康 | 准实验或对照评估 | 3 | 是 | 泰国 | 2025 学年第三学期，持续 3 周（3 小时抗菌药物大课至期中考试之间）；论文于 2026-11-30 发表于 Korean Journal of Medical Education | 92 名注册学生（2 个既有班级随机分派：AI 组 48 人、对照组 44 人），87 人完成前后测纳入分析（AI 组 45 人、对照组 42 人），另开展焦点小组访谈 |

## 按学段分类：终身学习（3）

| 编号 | 标题 | 视角 | 学科 | 研究设计 | 证据强度 | 免费可复现 | 国家/地区 | 实施时间 | 覆盖面 |
|---|---|---|---|---|---|---|---|---|---|
| [ATC-005](cases/lifelong/005-us-self-directed-language-learning-chatgpt.md) | 成人自学者用 ChatGPT 进行自主在线语言学习：276 份问卷与 11 个访谈揭示的用法、效果与局限 | 学 | 语言与读写 | 定性访谈与一线案例 | 1 | 是 | 美国 | 数据采集具体时间出处未披露；论文发表于 2024 年（Online Learning 28(3)） | 276 份问卷、11 个一对一访谈 |
| [ATC-006](cases/lifelong/006-us-cs50-duck-ai-teaching-assistant.md) | 哈佛 CS50（含大规模开放在线课程）的 AI 助教 CS50 Duck：从“直接给答案”到像人类助教一样引导，以及教学团队的持续评估改进 | 教与学 | 计算机与编程 | 大规模运行数据分析 | 2 | 否 | 美国 | 2023 年开发部署（夏季 70 名学生测试，秋季扩展）；运行数据截至 2024 年 11 月中旬；助教评估在 2024 年夏与 2024 年秋；论文发表于 SIGCSE TS 2025 | 截至 2024 年 11 月中旬约 211,000 名学生使用过 duck，累计 1,000 万次提问；2024 年夏 29 名助教完成 1,309 次比较，2024 年秋 72 名助教完成 480 次比较 |
| [ATC-013](cases/lifelong/013-global-stanford-code-in-place-gpt4-rct.md) | 斯坦福 Code in Place 全球免费编程课的 GPT-4 随机对照试验：提供 GPT-4 聊天降低了整体课程参与，但使用者的考试成绩估计有所提高 | 学 | 计算机与编程 | 随机对照试验（RCT） | 5 | 否 | 跨国（146 个国家） | 2023 年；课程 2023-04-24 开始，5 月 8 日随机分组，GPT-4 在第 4 周开始提供，5 月 24–26 日进行可选的诊断性考试；论文 v2 发布于 2025-07-15 | 获准注册 8,762 名学生；第 1 周后仍活跃的 5,831 名进入实验，其中处理组 3,581 名（60%）、对照组 2,250 名（40%）；处理组中 510 名（14.2%）在期中考试前使用了 GPT-4；来自 146 个国家 |

## 待复核

这些案例的部分数字暂时无法在原文中重新确认，详见各卡“关键数字定位”中标“待人工核对”的条目。

- [ATC-001](cases/k12/001-uk-eef-aila-lesson-planning-rct.md) 英国 Oak National Academy 的 AI 备课助手 Aila：E…
- [ATC-009](cases/higher-ed/009-cn-tsinghua-maic-multi-agent-classroom.md) 清华大学 MAIC 多智能体课堂：AI 教师、AI 助教与 AI 学伴共同授课，…
- [ATC-014](cases/k12/014-jp-nagaoka-llm-tts-lesson-video-system.md) 日本长冈技术科学大学半自动 AI 课程视频生成系统：245 名高中生自评显示 T…

## 回访计划

每条案例在核实或上次回访一年后回访一次，确认这个做法是否还在使用。

| 编号 | 回访状态 | 到期日 |
|---|---|---|
| [ATC-001](cases/k12/001-uk-eef-aila-lesson-planning-rct.md) | 未回访 | 2027-12-22 |
| [ATC-014](cases/k12/014-jp-nagaoka-llm-tts-lesson-video-system.md) | 未回访 | 2027-12-22 |
| [ATC-002](cases/k12/002-sg-northoaks-primary-sls-ai-assistants.md) | 未回访 | 2027-12-23 |
| [ATC-003](cases/higher-ed/003-us-harvard-ps2-ai-tutor-rct.md) | 未回访 | 2027-12-23 |
| [ATC-004](cases/higher-ed/004-au-sydney-biology-cogniti-agents.md) | 未回访 | 2027-12-23 |
| [ATC-005](cases/lifelong/005-us-self-directed-language-learning-chatgpt.md) | 未回访 | 2027-12-23 |
| [ATC-006](cases/lifelong/006-us-cs50-duck-ai-teaching-assistant.md) | 未回访 | 2027-12-23 |
| [ATC-007](cases/k12/007-tr-high-school-math-gpt-tutor-guardrails-rct.md) | 未回访 | 2027-12-23 |
| [ATC-008](cases/k12/008-ng-edo-ai-afterschool-english-rct.md) | 未回访 | 2027-12-23 |
| [ATC-009](cases/higher-ed/009-cn-tsinghua-maic-multi-agent-classroom.md) | 未回访 | 2027-12-23 |
| [ATC-010](cases/higher-ed/010-cn-anhui-medical-gpt-history-taking-rct.md) | 未回访 | 2027-12-23 |
| [ATC-011](cases/higher-ed/011-de-munster-llm-patient-simulation-feedback-rct.md) | 未回访 | 2027-12-23 |
| [ATC-012](cases/higher-ed/012-nl-graduate-programming-llm-substitutive-use.md) | 未回访 | 2027-12-23 |
| [ATC-013](cases/lifelong/013-global-stanford-code-in-place-gpt4-rct.md) | 未回访 | 2027-12-23 |
| [ATC-015](cases/higher-ed/015-kr-pusan-5e-earth-science-lesson-planning.md) | 未回访 | 2027-12-23 |
| [ATC-016](cases/higher-ed/016-cn-music-teacher-education-genai-lesson-planning.md) | 未回访 | 2027-12-23 |
| [ATC-017](cases/higher-ed/017-ph-preservice-filipino-lesson-plan-experiment.md) | 未回访 | 2027-12-23 |
| [ATC-018](cases/higher-ed/018-cl-uai-econometrics-gpt-guidance-rcts.md) | 未回访 | 2027-12-23 |
| [ATC-019](cases/higher-ed/019-th-sut-pharmacology-voluntary-chatbot-quasi-exp.md) | 未回访 | 2027-12-23 |

_数据截至：2026-12-23_
