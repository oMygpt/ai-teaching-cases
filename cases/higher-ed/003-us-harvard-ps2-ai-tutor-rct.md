---
id: ATC-003
title: 哈佛大学 PS2 物理课 AI 导师随机交叉试验：按教学最佳实践设计的 AI 导师让学生学得更多、用时更少
title_en: "AI tutoring outperforms in-class active learning: an RCT introducing a novel research-based design in an authentic educational setting (Kestin et al., Scientific Reports, 2025)"
stage: 高校
perspective: 学
ai_role: 苏格拉底式导师
deployment_mode: 机构自建或定制系统
evidence_level: 随机对照试验（RCT）
subject: 物理（生命科学方向的大学物理导论）
country_region: 美国
location: 美国·马萨诸塞州剑桥·哈佛大学物理系 Physical Sciences 2（PS2）课程
time_window: 2023 年秋季学期第 9、10 周；论文发表于 2025 年
participants: PS2 课程本科生；研究者 Greg Kestin、Kelly Miller 等（哈佛大学物理系与工程与应用科学学院）
scale_coverage: 课程共 233 名学生，194 名符合纳入条件；两周、两个主题（表面张力、流体流动）
language: 英语
source_language: 英语
institution_or_role: 哈佛大学物理系，Physical Sciences 2（PS2）课程
tools_models:
  - GPT-4
  - 课程团队自研的 AI 导师平台（按题目组织的结构化课程）
stage_of_activity:
  - 课前/居家自学新内容
  - 概念理解与习题练习
  - 即时个性化反馈
reusability: 高
subject_area: 自然科学
model_era: GPT-4 级模型（2023–2024）
evidence_detail:
  sample_n: 194
  sample_unit: 学生
  duration: 2 周（每周 1 个主题，交叉设计）
  implementer: 研究者兼任课教师
  outcome_types:
    - 客观学业成绩
    - 自评与满意度
  tested_without_ai: 是
  independent_evaluation: 否
practicality:
  cost_access: 需机构平台或定制开发
  resource_level: 中
  class_size: "大班或大规模（>60 人）"
  teacher_prep: 高
unesco_cft:
  - 4.2 AI–pedagogy integration
  - 4.3 AI-enhanced pedagogical transformation
followup:
  status: 未回访
  last_checked: null
  note: ""
verified_date: 2026-12-23
source_urls:
  - https://www.nature.com/articles/s41598-025-97652-6
  - https://github.com/HarvardAItutor/Study-Data-v4
tags:
  - AI导师
  - 随机对照试验
  - 交叉设计
  - 主动学习
  - 提示词设计
  - 自定进度
status: 已更新
notion_page_id: "43e58c9276f781e7badbc6862942bbcc"
---

# 哈佛大学 PS2 物理课 AI 导师随机交叉试验：按教学最佳实践设计的 AI 导师让学生学得更多、用时更少

## 教师速读卡

- **做了什么**：哈佛大学物理导论课（PS2）把一节课换成按教学原则设计的 GPT-4 导师：学生在家逐题逐步与 AI 对话学习，与课堂同伴教学法做交叉随机对照，共两周、两个主题。
- **效果如何**：AI 组后测中位数 4.5，课堂主动学习组 3.5，学习增益是后者的两倍多；分位数回归估计效应量 0.73–1.3 SD；AI 组用时中位数 49 分钟，投入度和动机自评也更高。
- **我可以怎么试**：【推论】挑一个学生第一次接触的难点，把题目拆成小步，在提示词里放进你写好的完整分步解答，让 AI 只引导、不代答，作为课前预习；课上时间留给更高阶的讨论。
- **需要准备**：每道题的分步解答和系统提示词、能按步骤推进的平台；作者称逐题准备需要几天，平台开发用了几个月。
- **最大的坑**：光靠提示词控制不住多步骤题的顺序，AI 会跳步；准确性依赖教师预先写好的答案。

## Teacher Quick Card

- **What they did**: Harvard's introductory physics course (PS2) replaced one class session with a GPT-4 tutor built on pedagogical best practices. Students worked through problems step by step at home, compared with in-class peer instruction in a two-week randomised crossover trial covering two topics.
- **What happened**: Median post-test was 4.5 for the AI group versus 3.5 for in-class active learning, more than double the learning gain. Quantile regression put the effect at 0.73–1.3 SD. AI students spent a median of 49 minutes and reported higher engagement and motivation.
- **Try it yourself** [Inference]: Pick a topic students meet for the first time, break problems into small steps, paste your full worked solution into the prompt, and have the AI guide rather than answer as pre-class work. Use class time for higher-order discussion.
- **What you need**: A step-by-step solution and system prompt for each problem, and a platform that enforces the step order. The authors report days of preparation per problem set and months of platform development.
- **Biggest pitfall**: A system prompt alone could not keep multi-part problems in sequence, and accuracy depended on teacher-written solutions.

## 基本档案（时间、地点、人员与覆盖面）

- **时间**：2023 年秋季学期第 9、10 周；论文 2025 年发表于 *Scientific Reports*。
- **地点**：美国马萨诸塞州剑桥，哈佛大学；PS2 是哈佛规模最大的物理课。
- **人员**：PS2 本科生；研究者为 Greg Kestin、Kelly Miller、Anna Klales 等。
- **覆盖面**：课程 233 名学生，其中 194 名符合纳入条件（同意参与、同时参加两种教学、完成全部前后测）；两周、两个主题。

## 教学背景与核心痛点

- 生成式 AI 聊天机器人通常被设计成“乐于助人”，而不是“促进学习”；不加引导地使用时，学生可能直接完成作业而不进行批判性思考。AI 导师还存在自信地给出错误答案、把正确答案判错等问题。
- 研究问题：如果把教育学和教育心理学的最佳实践写进 AI 导师的设计，它与当前公认较好的**课堂主动学习**相比效果如何？

## 教学与技术设计（如何设计）

- **实验设计**：交叉设计。学生分为两组，连续两周分别体验两种教学方式：第一周第 1 组在家上 AI 支持的课，第 2 组在课堂上主动学习；第二周互换。第一周主题为表面张力，第二周为流体流动。每节课前做前测，课后做后测，并回答关于投入度、愉悦感、动机和成长型思维的 4 个问题。
- **对照条件**：课堂主动学习采用同伴教学法（peer instruction）加教师反馈。
- **七条设计原则**：促进主动学习、管理认知负荷、促进成长型思维、脚手架式推进、保证信息与反馈准确、及时且有针对性的反馈、允许自定进度。
- **提示词**：通过精心编写的系统提示词落实主动学习、认知负荷管理和成长型思维。
- **平台结构**：研究发现系统提示词**无法可靠地**为多步骤问题提供结构，AI 导师偶尔会跳着讲或讲到无关部分，因此平台被设计为**引导学生按顺序逐部分完成每道题**。
- **准确性护栏**：为避免“幻觉”，团队**没有让 GPT-4 自行生成解答**，而是在提示词中加入教师预先写好的完整分步解答。
- **防偏措施**：由独立于 AI 设计者的团队成员命题，防止测试题影响教学或 AI 设计。

## 实际使用方式（如何用 AI）

- AI 组学生在家通过 AI 导师平台学习，与 AI 导师进行对话式互动，按平台引导逐题、逐部分推进。
- 学生可以自定进度：需要更多时间建立概念理解的学生可以多花时间，熟悉内容的学生可以更快完成。
- 学习时长：AI 组中位数 49 分钟；70% 的学生用时少于课堂学习的 60 分钟。

## 实证效果与关键数据（达到了什么效果）

- **后测成绩**：AI 组后测中位数 **4.5**（N=142），课堂主动学习组 **3.5**（N=174）；以前测基线（中位数 2.75，N=316）为参照，AI 组的学习增益中位数是课堂主动学习组的**两倍多**。Mann–Whitney 秩和检验差异显著（z = -5.6）。
- **效应量**：线性回归在控制前测、期中成绩、FCI、先前 ChatGPT 使用经验、主题、试卷版本和学习时长后，效应量为 0.63；由于后测存在天花板效应，作者认为这是低估，分位数回归估计效应量在 **0.73–1.3 个标准差**之间。
- **学习体验**：AI 组学生报告的投入度（均值 4.1 vs 3.6）和动机（3.4 vs 3.1）显著更高；愉悦感和成长型思维两组无显著差异。
- **83%** 的学生认为 AI 导师的解释与课堂教师的解释一样好或更好。
- 学习时长与后测成绩之间没有相关性。

## 意义、价值与可迁移性（意义和价值）

- **价值**：说明 AI 导师的效果取决于教学设计，而不是模型本身；个性化、即时反馈和自定进度是课堂难以持续做到的两点。
- **作者建议的整合方式**：把 AI 导师用作学生首次深入接触有挑战性内容的课前学习（类似翻转课堂），把课堂时间留给高阶问题解决、项目和小组合作；AI 导师不应取代课堂教学。
- **可复制前提**：有经验的教师编写题目级提示词和分步解答；平台提供结构化推进；内容适合理解/应用/分析层次的学习目标。
- **给教师的教学设计要点**：
  1. **流程嵌入点**：【出处】作者建议像翻转课堂那样，把 AI 导师用于学生首次接触有挑战性的内容，课堂时间留给高阶问题解决、项目和小组合作；AI 导师不应取代课堂教学。
  2. **提示词/护栏设计**：【出处】系统提示词落实主动学习、认知负荷管理和成长型思维；为防止“幻觉”，提示词中加入了教师预写的完整分步解答；由于提示词无法可靠控制多步骤题的推进顺序，平台被设计为引导学生按顺序逐部分完成。【推论】用通用工具复现时，至少把题目拆成单步对话，每步贴入对应的标准解答。
  3. **作业与评价怎么改**：【出处】前测与后测由独立于 AI 设计者的团队成员命题；后测在不使用 AI 的条件下完成。【推论】自己试点时也让学生在不用 AI 的小测中检验学习效果，而不只看与 AI 对话时的表现。
  4. **避坑提醒**：【出处】作者不认为结构化 AI 导师在所有情境下都优于课堂主动学习，例如需要综合多个概念和高阶批判性思维的情境；并提醒避免在学生可能把 AI 当作逃避思考的“拐杖”的情境中使用。

## 踩坑、局限与反思

- **提示词本身不够**：仅靠系统提示词无法可靠地控制多步骤问题的推进顺序，需要平台层面的结构化流程。
- **准确性依赖预写答案**：AI 导师依赖教师预先写好的分步解答。
- **准备成本**：为每道题准备系统提示词和解答、转换格式、逐题测试对话并迭代需要几天；开发考虑教学原则的 AI 导师平台软件花了**几个月**。
- **适用边界**：作者明确表示，并不认为结构化 AI 导师在所有情境下都优于课堂主动学习，例如需要综合多个概念和高阶批判性思维的情境。
- **防止“拐杖”效应**：作者提醒，应避免在学生可能把 AI 当作逃避思考的捷径的情境中使用 AI。

## 原始出处与核查记录

- [Nature Scientific Reports：AI tutoring outperforms in-class active learning: an RCT introducing a novel research-based design in an authentic educational setting](https://www.nature.com/articles/s41598-025-97652-6)
- [研究数据：HarvardAItutor/Study-Data-v4（GitHub）](https://github.com/HarvardAItutor/Study-Data-v4)
- 文献：Kestin, G., Miller, K., Klales, A. et al. *Scientific Reports* 15, 17458 (2025). https://doi.org/10.1038/s41598-025-97652-6
- 核查记录：2026-12-22 打开论文全文核对样本、设计、数据与局限，链接可访问。
- **关键数字定位**：
  - 后测中位数 4.5（N=142）vs 3.5（N=174）、前测基线 2.75（N=316）、z = -5.6：Scientific Reports 论文 PDF 第 2 页（Results）。
  - 效应量 0.63、分位数回归 0.73–1.3 SD：PDF 第 3 页。
  - 投入度 4.1 vs 3.6、动机 3.4 vs 3.1：PDF 第 4 页。
  - 用时中位数 49 分钟、70% 学生少于 60 分钟：PDF 第 2 页；83% 认为解释同样好或更好：PDF 第 5 页。
  - 233 名学生、194 名纳入：PDF 第 7 页（Methods）。
  - 提示词无法可靠控制多步骤题：PDF 第 4 页；提示词加入分步解答：PDF 第 5 页；平台开发“several months”：PDF 第 8 页；“拐杖”提醒与“不应取代课堂教学”：PDF 第 6 页。
- 核查记录（v3 回填）：2026-12-23 重新获取原始出处，逐项定位关键数字，并为教学设计要点标注【出处】/【推论】。
