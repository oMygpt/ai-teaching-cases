---
id: ATC-012
title: 荷兰高校研究生编程课现场研究与德国实验室实验：让 ChatGPT 代写解答的“替代式使用”与请求讲解的“补充式使用”对学习的影响不同
title_en: "AI Meets the Classroom: When Do Large Language Models Harm Learning? (Lehmann, Cornelius & Sting, arXiv:2409.09047, 2025)"
stage: 高校
perspective: 学
ai_role: 个性化练习与自学伴侣
deployment_mode: 通用大模型+教师设计工作流
evidence_level: 准实验或对照评估
subject: Python 编程（研究生信息系统与商业分析课程；实验室实验为 Python 学习）
country_region: 荷兰
location: 荷兰·一所公立大学（现场研究，校名出处未披露）；实验室实验在德国一所公立大学的实验室受试者库中进行
time_window: 现场研究为 2023 年春季；实验室实验于 2024 年 6 月进行；论文 v2 发布于 2025-03-08
participants: 两门研究生编程课的学生；实验室实验参与者为在读学生；科隆大学与鹿特丹管理学院（伊拉斯姆斯大学）研究者
scale_coverage: 现场研究：信息系统课程 56 名学生、商业分析课程 57 名学生，共 6,594 个有效“学生—题目”观测；实验室实验 2 招募 108 人、分析 107 人，实验 3 分析 69 人
language: 英语（论文语言）
source_language: 英语
institution_or_role: 科隆大学、鹿特丹管理学院研究者开展的现场研究与实验室实验
tools_models:
  - ChatGPT（现场研究期间主要可用的大语言模型聊天机器人，对应 gpt-3.5-turbo-0613）
  - 实验室实验中的大语言模型
stage_of_activity:
  - 每周编程作业
  - 自主练习
  - 前后测
reusability: 中
subject_area: 计算机与编程
model_era: 早期聊天模型（2022–2023，如 GPT-3.5）
evidence_detail:
  sample_n: 113
  sample_unit: 学生（现场研究；另有实验室实验 107 人与 69 人）
  duration: 现场研究 4–5 周；实验室实验 45 分钟学习阶段
  implementer: 学习者自主
  outcome_types:
    - 客观学业成绩
  tested_without_ai: 是
  independent_evaluation: 是
practicality:
  cost_access: 免费工具即可复现
  resource_level: 中
  class_size: 常规班（31–60 人）
  teacher_prep: 低
unesco_cft:
  - 4.2 AI–pedagogy integration
  - 1.1 Human agency
followup:
  status: 未回访
  last_checked: null
  note: ""
verified_date: 2026-12-23
source_urls:
  - https://arxiv.org/abs/2409.09047
tags:
  - 编程学习
  - 替代式使用
  - 补充式使用
  - 准实验
  - 实验室实验
  - 反例与警示
  - 欧洲高校
status: 已更新
notion_page_id: "43e58c9276f781389719ddbcbd8c5961"
---

# 荷兰高校研究生编程课现场研究与德国实验室实验：让 ChatGPT 代写解答的“替代式使用”与请求讲解的“补充式使用”对学习的影响不同

## 教师速读卡

- **做了什么**：荷兰两门研究生 Python 课（共 113 人）中，研究者用“提交代码与 ChatGPT 生成代码的相似度”识别学生是否让 AI 代写，并利用 ChatGPT 宕机做准实验；另在德国做了两项预注册的实验室实验。
- **效果如何**：完全照交 AI 代码不影响当前题目成绩，但之后所有题目的成绩下降 0.06；实验室里“能不能用 AI”对整体学习无显著影响，但请 AI 讲解的人理解更深，请 AI 给解答的人覆盖更广、理解更浅。
- **我可以怎么试**：【推论】明确告诉学生“请 AI 解释，不请 AI 代写”，在课程工具里关闭粘贴代码；再用一次口头讲解代码或不借助 AI 的小测，帮学生校准对自己水平的判断。
- **需要准备**：一条清楚的 AI 使用规则、可禁用复制粘贴的工具（可选）、不借助 AI 的检测。
- **最大的坑**：AI 帮了基础好的学生、却拖累基础弱的学生；能用 AI 的学生高估了自己学到的东西；靠学生自觉遵守规则很难落实。

## Teacher Quick Card

- **What they did**: In two graduate Python courses in the Netherlands (113 students), researchers estimated AI ghost-writing from how similar submitted code was to ChatGPT-generated code, using ChatGPT outages as a quasi-experiment. They also ran two pre-registered lab experiments in Germany.
- **What happened**: Submitting code identical to ChatGPT's did not change the score on that exercise but lowered scores on all later exercises by 0.06. In the lab, access to an LLM had no significant overall effect, but students who asked for explanations understood more deeply, while those who asked for solutions covered more topics but understood each less.
- **Try it yourself** [Inference]: Tell students plainly to "ask the AI to explain, not to write it for you", disable code pasting in course tools, and use an oral code walkthrough or an AI-free quiz to help students calibrate how much they have actually learned.
- **What you need**: A clear AI-use rule, optionally a tool that can block copy-paste, and an AI-free check.
- **Biggest pitfall**: The LLM helped students with more prior knowledge but hurt those with less, students with access overestimated what they had learned, and voluntary use rules are hard to keep.

## 基本档案（时间、地点、人员与覆盖面）

- **时间**：现场研究为 2023 年春季；两个实验室实验于 2024 年 6 月进行；论文第二版 2025 年 3 月 8 日发布于 arXiv。
- **地点**：现场研究在荷兰一所公立大学进行（校名出处未披露）；实验室实验从德国一所公立大学的实验室受试者库招募。
- **人员**：研究生编程课学生；实验室实验参与者均为在读学生；研究者为 Matthias Lehmann、Philipp B. Cornelius、Fabian J. Sting。
- **覆盖面**：信息系统（IS）课程 56 名学生、商业分析（BA）课程 57 名学生，没有学生同时修两门课；实验室实验 2 招募 108 人，按预注册筛选排除 1 人后分析 107 人；实验 3 分析 69 人。

## 教学背景与核心痛点

- 大语言模型对学习的影响存在争议：有研究显示有帮助，也有研究显示有害。
- 以往研究往往限制大语言模型的用途，尤其是限制替代式使用；但大量学习发生在无人监督的场景中，学生可以自由使用 ChatGPT 等不受限制的工具。
- 研究问题：不受限制的大语言模型何时帮助学习、何时损害学习？

## 教学与技术设计（如何设计）

- **现场研究**：两门研究生编程课内容与考核相同（BA 课少一次 Python 讲座）；IS 课 5 周 5 次讲座，BA 课 4 周 4 次讲座。每次讲座配一份在线编程平台上的编程作业，学生有三天完成，作业成绩计入课程成绩。学生可以多次提交代码，立即看到成绩和错误信息，只对最后一次提交评分。
- **使用行为的测量**：研究者无法直接观察学生是否使用 ChatGPT，因此用学生最终提交的代码与 ChatGPT 生成代码的相似度作为代理指标；对每道题调用 ChatGPT 50 次，取最大相似度。
- **识别策略**：双向固定效应模型，并以 OpenAI 状态页报告的 ChatGPT 服务中断作为工具变量，利用 ChatGPT 可用性的外生变化估计准实验效应。
- **实验室实验**：预先注册并有激励；受试者先做前测，再在 45 分钟学习阶段学习 Python，最后做后测；前后测各 20 道编程题，限时 20 分钟。随机分配是否可以使用大语言模型。实验 2 禁止复制粘贴，实验 3 允许所有参与者复制粘贴。
- **概念框架**：作者把学习结果分解为覆盖主题的数量和对每个主题的理解深度，并把使用方式分为“替代式”（如让大语言模型生成练习解答）和“补充式”（如请大语言模型讲解）。

## 实际使用方式（如何用 AI）

- 现场研究中，学生在完成课后编程作业时可以自行使用 ChatGPT；研究只能观察到学生提交的解答是否与 ChatGPT 生成的代码相似，即替代式使用。
- 实验室实验中，处理组可以随时与大语言模型对话，内容不限，并可用按钮重置对话。
- 探索性分析根据学生发送给大语言模型的消息区分替代式使用与补充式使用。

## 实证效果与关键数据（达到了什么效果）

- **现场研究**：固定效应模型中，当前题目的 ChatGPT 相似度与当前题目成绩正相关（0.18），而此前题目的累计 ChatGPT 相似度与当前题目成绩负相关（−0.02）。工具变量模型中，当前题目相似度的效应不再显著；如果学生提交的代码与 ChatGPT 生成的解答完全相同，当前题目成绩不变，但**之后所有题目的成绩下降 0.06**。作者认为，学生越多地用大语言模型生成解答来替代自己的学习，学到的就越少，在后续题目上表现越差。
- **实验室实验**：两个预先注册的实验室实验中，是否能使用大语言模型对整体学习结果**没有显著影响**；实验 2 中处理组与对照组的后测减前测差异不显著（p = 0.376）。
- **探索性分析**：请求练习解答的学生覆盖的主题更多，但对每个主题的理解更浅；请求讲解的学生没有增加主题数量，但提高了对主题的理解。
- **先前知识差异**：大语言模型支持先前知识较多的学生学习，但损害先前知识较少的学生的学习；作者认为不受限制的大语言模型会扩大教育中的不平等。
- **自我评估**：能使用大语言模型的学生高估了自己学到的东西。
- **复制粘贴**：能否复制粘贴是使用行为的强决定因素，会显著增加学生向大语言模型索要解答的次数。

## 意义、价值与可迁移性（意义和价值）

- **价值**：提供了一个边界案例，说明大语言模型对学习的影响取决于学生如何使用它，以及如何衡量学习结果。
- **作者的建议**：在学习时间不是强约束的实际场景中，理解比覆盖量更重要，大语言模型应被用来补充而不是替代学生的学习活动。
- **设计启示**：对界面做一个小改动（禁用复制粘贴）可以提高与大语言模型互动的即时成本，从而抵消学习投入的减少；作者希望其核心原则——用丰富的解题支持激发学习者的思维投入，同时抑制被动或表面化的使用——能为 AI 支持的培训项目提供参考。
- **适用边界**：现场研究只观察到替代式使用；探索性发现需要在受控实验和更多现场数据中复制。
- **给教师的教学设计要点**：
  1. **流程嵌入点**：【出处】现场研究中，学生在计分的课后编程作业里自发使用 ChatGPT；用 AI 生成解答替代自己的练习，与后续题目成绩下降相关。【推论】在计分作业之前安排一段“只请 AI 讲解”的练习时间，把讲解式用法变成课程流程的一部分。
  2. **提示词/护栏设计**：【出处】能否复制粘贴是使用行为的强决定因素，允许复制粘贴会显著增加学生索要解答的次数；作者认为禁用复制粘贴这种小改动能提高互动的即时成本，抵消学习投入的减少。【推论】课程定制的 AI 工具可默认关闭粘贴代码，并在提示词中要求它先讲思路再给片段。
  3. **作业与评价怎么改**：【出处】作者认为在学习时间不是强约束的场景中，理解比覆盖量更重要；能使用大语言模型的学生高估了自己学到的东西。【推论】加入口头讲解代码、不借助 AI 的小测等环节，帮学生校准自我评估。
  4. **避坑提醒**：【出处】大语言模型支持先前知识较多的学生，但损害先前知识较少的学生，作者认为不受限制的使用会扩大不平等；由于自我控制难、模型能力增强，自愿性使用规范可能难以实现。【推论】对基础薄弱的学生给出更明确的约束和更多人工支持。

## 踩坑、局限与反思

- **学生偏好替代式使用**：结果显示学生更倾向于用大语言模型替代而不是补充自己的学习活动，作者认为这可能与学习需要努力、学生存在自我控制问题有关。
- **自愿规范难以落实**：作者指出，由于使用者难以保持自我控制、大语言模型能力不断增强，遵守自愿性使用规范可能难以实现。
- **测量局限**：现场研究用代码相似度代理 ChatGPT 使用，存在测量误差；只能观察提交的解答，无法观察其他支持学习的用法。
- **研究局限**：探索性分析需要进一步复制；研究抽象掉了理解的神经层面构成，如概念理解与记忆。

## 原始出处与核查记录

- [arXiv: AI Meets the Classroom: When Do Large Language Models Harm Learning?](https://arxiv.org/abs/2409.09047)
- 文献：Lehmann, M., Cornelius, P. B., & Sting, F. J. (2025). arXiv:2409.09047v2.
- 核查记录：2026-12-22 下载论文全文，核对现场研究设计、工具变量结果、实验室样本与探索性结论；链接可访问。
- **关键数字定位**（页码为 arXiv 论文 v2 PDF 页序）：
  - 当前题目相似度系数 0.18、累计相似度 −0.02：PDF 第 11 页；完全照交时后续成绩下降 0.06：PDF 第 12 页。
  - IS 课 56 人、BA 课 57 人：PDF 第 7 页。
  - 实验 2 招募 108 人、分析 107 人，后测减前测差异 p = 0.376：PDF 第 15 页；实验 3 分析 69 人：PDF 第 17 页。
- 核查记录（v3 回填）：2026-12-23 重新获取原始出处，逐项定位关键数字，并为教学设计要点标注【出处】/【推论】。
