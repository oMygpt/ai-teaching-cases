---
id: ATC-007
title: 土耳其高中数学课堂 GPT-4 导师随机对照试验：无护栏的 GPT Base 让练习成绩提高 48%，但撤掉 AI 后的考试成绩比对照组低 17%；带护栏的 GPT Tutor 基本消除了这一下降
title_en: "Generative AI without guardrails can harm learning: Evidence from high school mathematics (Bastani et al., PNAS, 2025)"
stage: K12
perspective: 学
ai_role: 苏格拉底式导师
deployment_mode: 机构自建或定制系统
evidence_level: 随机对照试验（RCT）
subject: 数学（组合、数列等，约占学期数学课程的 15%）
country_region: 土耳其
location: 土耳其·安卡拉（论文致谢合作学校为 TED Ankara Koleji）·一所大型高中
time_window: 2023–2024 学年秋季学期；论文 2025-06-25 在线发表于 PNAS
participants: 9、10、11 年级高中生；授课数学教师与现场工作人员；宾夕法尼亚大学研究团队（Hamsa Bastani、Osbert Bastani、Alp Sungu 等）与合作学校
scale_coverage: 约 50 个班级、近 1,000 名学生；4 次 90 分钟实验课；共 57 道练习题
language: 英语（论文语言；课堂授课语言出处未单独说明）
source_language: 英语
institution_or_role: 宾夕法尼亚大学沃顿商学院等研究团队与土耳其一所大型高中合作开展的现场随机对照试验
tools_models:
  - GPT-4（OpenAI）
  - 研究团队定制的数学辅导程序：GPT Base（模仿 ChatGPT 的普通对话界面）与 GPT Tutor（加入教师设计护栏）
stage_of_activity:
  - 课堂复习后的练习环节
  - 无 AI 的闭卷考试
  - 学生与 AI 对话行为分析
reusability: 高
subject_area: 数学
model_era: GPT-4 级模型（2023–2024）
evidence_detail:
  sample_n: 1000
  sample_unit: 学生（约数）
  duration: 4 次 90 分钟实验课（一个学期内）
  implementer: 研究团队
  outcome_types:
    - 客观学业成绩
    - 行为与使用数据
  tested_without_ai: 是
  independent_evaluation: 否
practicality:
  cost_access: 需付费订阅或商业产品
  resource_level: 中
  class_size: 小班（≤30 人）
  teacher_prep: 高
unesco_cft:
  - 4.2 AI–pedagogy integration
  - 2.2 Safe and responsible use
followup:
  status: 未回访
  last_checked: null
  note: ""
verified_date: 2026-12-23
source_urls:
  - https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/
  - https://github.com/obastani/GenAICanHarmLearning
tags:
  - 拐杖效应
  - 护栏设计
  - 随机对照试验
  - 高中数学
  - 过度依赖
  - 反例与警示
status: 已更新
notion_page_id: "43e58c9276f781d1b142d28a1ef75727"
---

# 土耳其高中数学课堂 GPT-4 导师随机对照试验：无护栏的 GPT Base 让练习成绩提高 48%，但撤掉 AI 后的考试成绩比对照组低 17%；带护栏的 GPT Tutor 基本消除了这一下降

## 教师速读卡

- **做了什么**：土耳其一所高中近 1,000 名学生在数学练习课上随机分成三组：对照组用课本，GPT Base 组用类似 ChatGPT 的普通 GPT-4 对话，GPT Tutor 组用加了教师护栏的 GPT-4（只给提示、提示词里写好正确解答和常见错误）。随后都参加不能用电脑的闭卷考试。
- **效果如何**：有 AI 时练习成绩分别提高 48%（Base）和 127%（Tutor）；撤掉 AI 后，Base 组考试比对照组低 17%，Tutor 组与对照组没有差异，也没有正向效果。
- **我可以怎么试**：【推论】让 AI 辅导练习时，先在提示词里写明“只给提示、不给答案”，并贴入你的标准解答和学生常见错误；练习后安排一次不用 AI 的同类题小测，看学生是否真的学会了。
- **需要准备**：逐题的标准解答与常见错误清单（劳动密集）、学生人手一台设备、一次不用 AI 的检测。
- **最大的坑**：练习成绩上涨会骗人。无护栏时学生会索要并照抄答案，而且学生自己意识不到这在损害学习。

## Teacher Quick Card

- **What they did**: Nearly 1,000 students at a Turkish high school were randomised by class in maths practice sessions: a control group with textbooks, a "GPT Base" group with a plain ChatGPT-like GPT-4 chat, and a "GPT Tutor" group whose GPT-4 had teacher-designed guardrails (hints only, with correct solutions and common mistakes in the prompt). All then sat a closed-book exam without computers.
- **What happened**: With AI, practice scores rose 48% (Base) and 127% (Tutor). Once AI was removed, the Base group scored 17% lower than the control on the exam, while the Tutor group was no different from the control and showed no gain either.
- **Try it yourself** [Inference]: If AI supports practice, tell it in the prompt to give hints and never answers, and paste in your worked solutions and common errors. Follow practice with a short AI-free quiz on similar items to check real learning.
- **What you need**: Worked solutions and common-error lists per problem (labour-intensive), a device per student, and an AI-free check.
- **Biggest pitfall**: Practice scores can mislead. Without guardrails, students ask for and copy answers, and they do not realise it harms their learning.

## 基本档案（时间、地点、人员与覆盖面）

- **时间**：2023–2024 学年秋季学期；论文于 2025 年 6 月 25 日在线发表于 *PNAS* 122(26): e2422633122（PMC 页面标注该文已有更正，更正编号 e2518204122）。
- **地点**：土耳其一所大型高中；论文致谢提到与 Tamer Atacan 和 TED Ankara Koleji 的研究合作。
- **人员**：9、10、11 年级学生；每个实验课堂有一名教师和一名工作人员在场；独立评分员按教师设计的评分标准评分；研究团队来自宾夕法尼亚大学沃顿商学院等。研究经宾夕法尼亚大学 IRB 批准（#853745）。
- **覆盖面**：约 50 个班级、近 1,000 名学生，4 次 90 分钟实验课；每个年级的实验课内容合计约占该学期数学课程的 15%。

## 教学背景与核心痛点

- 生成式 AI 已被证明能提升工作效率，但它如何影响人学习新技能尚不清楚。学习对长期能力很关键，尤其是因为生成式 AI 并不可靠，使用者必须检查其输出。
- 许多生成式 AI 应用以“自动化任务”为目标，没有考虑对学习的影响；类似 ChatGPT 的工具已经在课外被学生广泛用于作业。
- 研究问题：GPT-4 导师的设计（提示词中是否加入保护学习的护栏）会如何影响高中生的数学学习？

## 教学与技术设计（如何设计）

- **工具**：研究团队基于 GPT-4 开发了定制的数学辅导程序，帮助学生完成教师提供的一系列练习题，有两个版本：
  - **GPT Base**：类似 ChatGPT 的简单对话界面，提示词包含当前练习题，并要求 GPT-4 充当导师、帮助学生解题。
  - **GPT Tutor**：使用相同的对话界面，但提示词额外加入两类护栏：① 要求 GPT-4 给学生提示而不直接给出答案；② 提供大量由教师给出的题目专属信息，包括一个或多个正确解答、学生常见错误以及如何反馈。这种逐题构建提示词的方式**劳动密集**，但能确保 GPT-4 不向学生提供错误反馈。GPT Tutor 还提供建议的提示语（suggested prompts）。
- 学生在两个版本中都看不到系统提示词。
- **实验课结构**（每次 90 分钟，分三个连续部分）：
  1. 教师复习此前讲过的主题（如组合），在黑板上讲解例题；
  2. 辅助练习：学生完成教师设计的练习题，随机干预只作用于这一自习环节；学生提交答案后，教师向全班简要讲解正确答案；
  3. 无辅助评估：闭卷、不能使用电脑的考试；考试中的每道题都与前一部分的某道练习题在概念上非常相似。
- **三组**：对照组照常练习，可使用课本和笔记，不提供设备；GPT Base 组和 GPT Tutor 组每名学生配一台笔记本电脑，可使用对应的辅导程序。第二、三部分教师不与学生互动，所有学生都在纸上提交练习和考试答案。练习和考试成绩都计入学生的最终成绩。
- **随机化**：该校学生被随机分配到班级（荣誉班除外，荣誉班不纳入主样本），再以班级为单位随机分配到对照组、GPT Base 组或 GPT Tutor 组。
- 研究预先注册，主要分析是比较各组无辅助考试成绩。

## 实际使用方式（如何用 AI）

- 在练习环节，GPT Base 组和 GPT Tutor 组学生可在笔记本电脑上与对应的 GPT 工具对话；学生可以在练习题之间自由切换。
- GPT 组学生观看了一段介绍工具的短视频，视频展示了有助于学习的提示方式。
- 教师和工作人员在场，确保学生在实验课期间不使用其他应用或网站。
- 实际对话行为：GPT Base 组学生最常做的是直接索要答案；GPT Tutor 组学生随着使用经验增加，更多是请求帮助或自己尝试作答。

## 实证效果与关键数据（达到了什么效果）

- **练习环节（有 AI）**：相对对照组（均值 0.28，满分 1），GPT Base 组提高 0.137，GPT Tutor 组提高 0.361，即分别提高 **48%** 和 **127%**。
- **无辅助考试（撤掉 AI）**：GPT Base 组比对照组低 0.054（满分 1），即比对照组平均水平低 **17%**；GPT Tutor 组与对照组在统计上无差异（−0.004），但**也没有观察到正向效果**。
- **GPT Base 的准确性**：用学生最常用的提问“What is the answer?”反复询问，GPT Base 平均只有 **51%** 的时候给出正确答案，42% 出现逻辑错误，8% 出现算术错误。
- **机制分析**：作者发现 GPT Base 的逻辑错误影响了练习成绩，但没有证据表明这种影响延续到对应的考试题；算术错误与逻辑错误对练习成绩的影响相近。作者据此认为，学生主要是在**照抄** GPT Base 的答案，把 GPT Base 当作“拐杖”。
- **互动差异**：GPT Tutor 组学生平均发送的消息更多，且随使用增加；GPT Base 组中只有一小部分对话属于“非表面化”对话（从未索要答案），GPT Tutor 组的这一比例明显更高。学生在 GPT Tutor 上花费的时间也更多。
- **学生感知**：有证据表明，学生并没有意识到照抄答案会降低自己的学习效果和后续表现。

## 意义、价值与可迁移性（意义和价值）

- **价值**：这是一个重要的警示案例——AI 在使用当下提升表现，不等于促进学习；同一个模型，提示词和护栏设计不同，学习结果就不同。
- **护栏设计要点**（来自 GPT Tutor）：要求给提示而不给答案；把教师写好的正确解答、常见错误和反馈方式写入提示词，降低错误反馈。
- **作者提出的方向**：GPT Tutor 仍然是被动应答，不会主动提问发现学生的误解；可以把已有的智能辅导系统的教学原则与生成式 AI 结合，或用多个提示词分工（一个识别误解，一个生成提示）；教育学生和教师更有效地使用生成式 AI；用 AI 辅助教师或人类导师，而不是替代他们。
- **适用边界**：结论来自单一学校、单一学科和短期结果，迁移到其他学科（如写作）需要另行验证。
- **给教师的教学设计要点**：
  1. **流程嵌入点**：【出处】AI 只用于 90 分钟课中段的“辅助练习”：前有教师复习讲解例题，后有闭卷、不能使用电脑的考试，每道考题都与一道练习题在概念上非常相似。【推论】想知道 AI 是否帮学生学会了，就在 AI 练习之后安排一次不用 AI 的同类题检测。
  2. **提示词/护栏设计**：【出处】GPT Tutor 的提示词要求给提示、不直接给答案，并加入教师提供的一个或多个正确解答、学生常见错误以及如何反馈；学生看不到系统提示词。被反复问“What is the answer?”时，无护栏的 GPT Base 平均只有 51% 的时候给出正确答案。
  3. **作业与评价怎么改**：【出处】有 AI 时的练习成绩大幅上升，并没有转化为撤掉 AI 后的考试成绩：GPT Base 组练习提高 48%，考试却比对照组低 17%。【推论】不要用学生借助 AI 完成的作业成绩来判断 AI 是否有效。
  4. **避坑提醒**：【出处】学生没有意识到照抄答案会降低自己的学习效果；护栏只起到止损作用（GPT Tutor 与对照组无差异）；逐题编写解答和常见错误是劳动密集型工作。研究只涉及一所学校、一个学科和短期结果。

## 踩坑、局限与反思

- **拐杖效应**：没有护栏时，学生通过索要和照抄答案使用 GPT-4，之后独立完成时表现更差。
- **练习成绩具有误导性**：练习环节成绩大幅提高，但撤掉 AI 后并没有转化为学习收益。
- **学生缺乏觉察**：学生没有意识到照抄会损害学习。
- **护栏只能止损**：GPT Tutor 基本消除了负面影响，但没有带来超过对照组的正向学习效果。
- **护栏成本高**：逐题编写教师解答和常见错误是劳动密集型工作。
- **实施偏差**：有 5 个班级课次因外部原因（如笔记本电脑未按时到）没有使用分配的处理；主分析采用意向治疗分析。
- **研究局限**：只涉及两种 GPT 导师、一个学科、一所土耳其高中；实验在 2023 年秋季进行，当时生成式 AI 还很新，模型和使用者的使用方式此后都有变化；受合作学校条件限制只考察短期结果。

## 原始出处与核查记录

- [PMC 全文：Generative AI without guardrails can harm learning: Evidence from high school mathematics（PNAS 2025）](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/)
- [公开数据与代码：obastani/GenAICanHarmLearning（GitHub）](https://github.com/obastani/GenAICanHarmLearning)
- 文献：Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). *PNAS*, 122(26), e2422633122. DOI: 10.1073/pnas.2422633122
- 核查记录：2026-12-22 下载 PMC 全文，逐项核对实验设计、三组结果、机制分析与局限；链接可访问。
- **关键数字定位**（PNAS 论文，PMC 全文版，按小节定位）：
  - 练习提高 48% 与 127%、考试低 17%、学生未意识到照抄的危害：「Abstract」小节。
  - 对照组练习均值 0.28、GPT Base +0.137、GPT Tutor +0.361、考试 −0.054 与 −0.004：「Main Results」小节。
  - GPT Base 正确率 51%、逻辑错误 42%、算术错误 8%、“What is the answer?”、57 道练习题：「GPT Errors vs. Student Performance.」小节。
  - 约 50 个班级、近 1,000 名学生、约占学期数学课程 15%、荣誉班不纳入、逐题构建提示词劳动密集：「Experimental Design」小节。
- 核查记录（v3 回填）：2026-12-23 重新获取原始出处，逐项定位关键数字，并为教学设计要点标注【出处】/【推论】。
