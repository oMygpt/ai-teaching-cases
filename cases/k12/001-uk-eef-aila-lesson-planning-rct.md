---
id: ATC-001
title: 英国 Oak National Academy 的 AI 备课助手 Aila：EEF 随机对照试验显示小学教师备课时间减少约四分之一，但使用意愿参差
title_en: "AI tool reduced primary teachers’ lesson planning time by a quarter, but views on the tool were mixed (EEF evaluation of Aila)"
stage: K12
perspective: 教
ai_role: 备课与教学设计助手
deployment_mode: 机构自建或定制系统
evidence_level: 随机对照试验（RCT）
subject: 小学全科（Key Stage 2）备课
country_region: 英国
location: 英国·108 所小学（具体地区出处未披露）·评估方为英国教育基金会（EEF）与国家教育研究基金会（NFER），工具由 Oak National Academy 开发
time_window: 2025 年秋季学期，持续 10 周；评估结果于 2026-10-06 发布
participants: 教授 Key Stage 2（7–11 岁）的小学教师；评估方 EEF 委托 NFER 执行
scale_coverage: 464 名教师、108 所学校，为期 10 周
language: 英语
source_language: 英语
institution_or_role: 英国教育基金会（EEF）委托国家教育研究基金会（NFER）评估；工具由 Oak National Academy 开发
tools_models:
  - Aila（Oak National Academy 的 AI 备课助手，基于国家课程对齐内容）
stage_of_activity:
  - 备课
  - 教学资源制作
reusability: 高
subject_area: 跨学科或通用
model_era: 出处未披露
evidence_detail:
  sample_n: 464
  sample_unit: 教师
  duration: 10 周
  implementer: 任课教师
  outcome_types:
    - 教师工作量
    - 作品质量评分
    - 自评与满意度
  tested_without_ai: 不适用
  independent_evaluation: 是
practicality:
  cost_access: 免费工具即可复现
  resource_level: 低
  class_size: 教师个人使用
  teacher_prep: 低
unesco_cft:
  - 3.2 Application skills
  - 4.1 AI-assisted teaching
followup:
  status: 未回访
  last_checked: null
  note: ""
verified_date: 2026-12-23
source_urls:
  - https://educationendowmentfoundation.org.uk/news/ai-tool-reduced-primary-teachers-lesson-planning-time-by-a-quarter-but-views-on-the-tool-were-mixed
  - https://educationendowmentfoundation.org.uk/projects-and-evaluation/projects/aila-teacher-choices-trial
  - https://labs.thenational.academy/
tags:
  - 教师减负
  - AI备课
  - 随机对照试验
  - 小学
  - 采纳率
status: 已更新
notion_page_id: "43e58c9276f7816d81e9f8ea27858094"
---

# 英国 Oak National Academy 的 AI 备课助手 Aila：EEF 随机对照试验显示小学教师备课时间减少约四分之一，但使用意愿参差

## 教师速读卡

- **做了什么**：英格兰 KS2 小学教师用 Oak National Academy 免费的 AI 备课助手 Aila 从零备课，一次生成教案、幻灯片、小测和练习纸；EEF 委托 NFER 做了 10 周的随机对照评估。
- **效果如何**：用 Aila 的教师每周备课约 2.5 小时，对照组约 3 小时 19 分钟，节省约 49 分钟（约 24%），质量评估未发现下降；但使用量随时间下降，不到五分之一的教师认为它实质改变了自己的教学。
- **我可以怎么试**：【推论】先拿它备你最不熟悉的主题或新课，把省下的时间用来按自己学生的情况改编；熟悉的课继续改编已有的好教案。
- **需要准备**：教师账号、一份你认可的课程标准或优质资源作为依据（Aila 对齐的是英格兰国家课程）、逐份审阅的时间。
- **最大的坑**：只发工具不会带来持续使用，10 周内使用量一直在下降。

## Teacher Quick Card

- **What they did**: Primary (Key Stage 2) teachers in England used Aila, Oak National Academy's free AI lesson assistant, to plan lessons from scratch (lesson plan, slides, quizzes, worksheet). EEF commissioned NFER to run a 10-week randomised trial.
- **What happened**: Aila users spent about 2.5 hours a week on planning versus about 3 hours 19 minutes in the comparison group, saving about 49 minutes (about 24%), with no drop in assessed quality. Use declined over time, and fewer than one in five teachers said it materially changed their teaching.
- **Try it yourself** [Inference]: Start with the topics you know least or brand-new lessons, and spend the time saved adapting the output to your own class. Keep adapting your existing good plans for familiar lessons.
- **What you need**: A teacher account, a curriculum or resource base you trust (Aila is aligned to England's national curriculum), and time to review every output.
- **Biggest pitfall**: Handing teachers a tool does not create lasting use; usage kept falling over the 10 weeks.

## 基本档案（时间、地点、人员与覆盖面）

- **时间**：试验在 2025 年秋季学期进行，持续 10 周；EEF 于 2026 年 10 月 6 日发布评估结果。
- **地点**：英国；参与学校的具体地区出处未披露。
- **人员**：教授 Key Stage 2（7–11 岁）的小学教师；评估由 EEF 委托 NFER 执行；工具由 Oak National Academy 开发。
- **覆盖面**：464 名教师、108 所学校。

## 教学背景与核心痛点

- 教师备课与资源准备是 K12 教师工作负担的重要来源。EEF 持续投入研究“生成式 AI 是否真的能帮助教师”，此前已在 2024 年 12 月发布过一项关于教师用 ChatGPT 辅助备课的试验。
- 本案例评估 Oak National Academy 开发的 AI 备课助手 **Aila**，关心两个问题：能否节省教师备课时间，以及是否影响备课质量。

## 教学与技术设计（如何设计）

- Aila 的定位是帮助教师**从零开始**准备新课和教学资源。
- 按 Oak 官方说明，Aila 基于 Oak 与国家课程对齐的内容，生成的一节课通常包含 1 份教案、1 份幻灯片、2 份小测和 1 份练习纸，均可编辑、可下载。
- **人机边界**：教师始终保留控制权，需要自行审阅并按学生情况调整；Oak 的表述是“you stay in control throughout”。
- **评估设计**（EEF “Teacher Choices” 试验）：一组教师被鼓励用 Aila 备课，对照组被告知不要使用 Aila，但**可以使用其他 AI 工具**。使用情况通过教师每周日记记录，并辅以访谈和入校观察。

## 实际使用方式（如何用 AI）

- 教师选择年级、学科和主题后，Aila 基于英国国家课程给出学习目标建议和课堂活动建议。
- 教师随后与 Aila 一起或离线修改完善教案，并生成/下载配套资源。
- 实践中，许多教师把 Aila 与已有的备课流程并用，部分教师更偏好原有流程或其他工具。

## 实证效果与关键数据（达到了什么效果）

- 使用 Aila 的教师平均每周花 **2.5 小时**备课和准备资源，未使用该工具的一组为 **3 小时 19 分钟**，平均每周节省约 **49 分钟**，即备课时间减少约 **四分之一（24%）**。
- 使用 Aila 的教师在资源和课程准备上花费的时间，是未使用该工具教师的 **76%**。
- 评估认为，借助 Aila 备出的课**质量没有下降**。
- **81%** 的 Aila 组教师至少使用过一次该工具。
- 职业早期的教师、或对学科知识不太有信心的教师，更可能觉得 Aila 有用，备课负担下降更明显。
- EEF 给这项试验的结果评为“high”安全等级，表示对结果有较高把握。
- 对照参照：2024 年 12 月发布的 ChatGPT 备课试验中，使用 ChatGPT 的教师备课总时长是不用任何 AI 工具的对照组的 **69%**。

## 意义、价值与可迁移性（意义和价值）

- **价值**：这是对公立 AI 备课工具进行的随机对照评估，说明 AI 备课助手可以在不降低教案质量的前提下节省教师时间，且对新手教师和学科信心不足的教师帮助更明显。
- **可复制前提**：工具内容与国家课程对齐；教师保留审阅和修改权；面向“从零备课”的需求。
- **适用边界**：对习惯改编已有教案的教师吸引力有限；节省的时间能否转化为更好的课堂教学，出处未给出证据。
- **给教师的教学设计要点**：
  1. **流程嵌入点**：【出处】Aila 定位于“从零准备一节新课”；职业早期或对学科知识信心不足的教师更可能觉得有用。【推论】优先用在新课、跨学科或不熟悉的主题上，熟悉的课仍以改编已有教案为主。
  2. **提示词/护栏设计**：【出处】Aila 基于与国家课程对齐的 Oak 内容生成，教师全程保留控制权，需要自行审阅并按学生情况调整。【推论】用通用大模型复现时，先把本校课程标准和已有优质资源给它作依据，不要让它凭空生成。
  3. **作业与评价怎么改**：【出处】这项试验衡量的是教师备课时间和资源质量，没有测量学生的学习结果。【推论】学校推广时应同时追踪学生层面的效果，而不只统计节省了多少时间。
  4. **避坑提醒**：【出处】10 周内使用频率和使用量都在下降；EEF 首席执行官指出，仅仅提供工具并不会带来持续采纳。【推论】安排固定的教研时间和同伴分享，把 AI 备课嵌进学校已有的备课流程。

## 踩坑、局限与反思

- **看法和使用情况参差**：部分教师认为 Aila 易用、与课程对齐、适合备不熟悉的主题；另一些教师更愿意改编已有教案或使用其他工具。EEF 推测这与 Aila 主要面向“从零备课”有关。
- **使用随时间下降**：在 10 周试验期内，Aila 的使用频率和使用量都在下降；此前的 ChatGPT 试验也出现了同样现象。
- **主观感受有限**：试验后调查中，**不到五分之一**的教师认为该工具对自己的教学和备课产生了实质性影响（EEF 也提到，这可能与教师起初备课信心较高有关）。
- EEF 首席执行官 Becky Francis：AI 能在不损害质量的前提下节省备课时间，但远不是减轻工作负担的“万能药”，**仅仅提供工具并不会带来持续采纳**。
- NFER 的 Ben Styles 提出的开放问题：新任教师或非本学科教师借助 GenAI 教案，究竟是弥补经验不足，还是反而可能导致课的质量下降，仍需后续研究。
- 对照组可以使用其他 AI 工具，因此比较的是“用 Aila”与“不用 Aila（但可能用其他 AI）”。

## 原始出处与核查记录

- [EEF 新闻稿：AI tool reduced primary teachers’ lesson planning time by a quarter, but views on the tool were mixed（2026-10-06）](https://educationendowmentfoundation.org.uk/news/ai-tool-reduced-primary-teachers-lesson-planning-time-by-a-quarter-but-views-on-the-tool-were-mixed)
- [EEF 项目页：Aila Teacher Choices trial](https://educationendowmentfoundation.org.uk/projects-and-evaluation/projects/aila-teacher-choices-trial)
- [Oak National Academy：Oak AI Experiments / Aila 介绍](https://labs.thenational.academy/)
- 核查记录：2026-12-22 打开上述页面核对数字、引语与时间；新闻稿与 Oak 页面链接可访问（EEF 项目页对脚本访问有时返回 403，浏览器可打开）。
- **关键数字定位**：
  - 每周约 2.5 小时 vs 3 小时 19 分钟、节省约 49 分钟、24%、76%、81%、“不到五分之一”：EEF 新闻稿（2026-10-06）正文；EEF 项目页正文与评估报告（2026-10-05 上传）执行摘要一致（评估报告写作 2.51 小时 vs 3.32 小时）。已人工核对（2026-12-23）。
  - 464 名教师、108 所学校：已人工核对（2026-12-23），准确。EEF 新闻稿：“a randomised controlled trial involving 464 teachers in 108 schools”；评估报告执行摘要：“randomly allocated 464 teachers from 108 schools”；报告表 11：随机分组 464 名（Aila 组 232、非 Aila 组 232），进入主要分析 416 名。EEF 项目页顶部信息栏确有“Schools: 86”，但同一页面正文写“The evaluation included data from 416 teachers from 108 primary schools across England”，与报告一致；“86”在评估报告和研究计划中均未作为学校数出现，判断为项目页信息栏的数据问题，不影响本卡。口径说明：464 名、108 所是随机分组时的样本，主要分析样本为 416 名教师（流失 48 名，10.3%）。
- 核查记录（v3 回填）：2026-12-23 重新获取原始出处，逐项定位关键数字，并为教学设计要点标注【出处】/【推论】。
- 人工核对记录：2026-12-23 重新打开 EEF 新闻稿、EEF 项目页，并下载[评估报告 PDF](https://d2tic4wvo1iusb.cloudfront.net/production/documents/projects/aila-lesson-planning_teacher-choices_evaluation-report.pdf)，原先标“待人工核对”的条目均已确认，数字不变。
