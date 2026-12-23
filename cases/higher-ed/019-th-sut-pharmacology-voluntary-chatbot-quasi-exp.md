---
id: ATC-019
title: 泰国苏兰拉里理工大学药理学自愿 AI 聊天机器人准实验：缺乏结构化教学支持导致 44.4% 学生零使用，成绩无差异且对照组投入度更高
title_en: "Voluntary access without structured support: a quasi-experimental study of adoption barriers, engagement, and learning outcomes of an artificial intelligence chatbot among Thai medical students in pharmacology education"
stage: 高校
perspective: 学
ai_role: 个性化练习与自学伴侣
deployment_mode: 机构自建或定制系统
evidence_level: 准实验或对照评估
subject: 医学药理学（抗菌药物）
country_region: 泰国
location: 泰国·呵叻府（Nakhon Ratchasima）·苏兰拉里理工大学医学院（Institute of Medicine, Suranaree University of Technology）
time_window: 2025 学年第三学期，持续 3 周（3 小时抗菌药物大课至期中考试之间）；论文于 2026-11-30 发表于 Korean Journal of Medical Education
participants: 选修《MED31 1103 医学药理学与毒理学原理》的一年级医学生；研究者为该院 Pimradasiri Srijiwangsa、Thapanee Roengrit、Suporn Pholwat
scale_coverage: 92 名注册学生（2 个既有班级随机分派：AI 组 48 人、对照组 44 人），87 人完成前后测纳入分析（AI 组 45 人、对照组 42 人），另开展焦点小组访谈
language: 泰语 / 英语（论文为英语）
source_language: 英语
institution_or_role: 泰国苏兰拉里理工大学医学院
tools_models:
  - PharmBot（基于 Google Apps Script + Gemini API gemini-2.5-flash-lite 自建抗菌药物对话复习助手）
stage_of_activity:
  - 课后自主复习
  - 苏格拉底式追问与即时纠错
reusability: 高
subject_area: 医学与健康
model_era: 推理与多模态模型（2025 起）
evidence_detail:
  sample_n: 87
  sample_unit: 学生（分析样本）
  duration: 3 周
  implementer: 研究者兼任课教师
  outcome_types:
    - 客观学业成绩
    - 行为与使用数据
    - 自评与满意度
  tested_without_ai: 是
  independent_evaluation: 否
practicality:
  cost_access: 免费工具即可复现
  resource_level: 低
  class_size: 常规班（31–60 人）
  teacher_prep: 中
unesco_cft:
  - 4.2 AI–pedagogy integration
  - 3.3 Creating with AI
followup:
  status: 未回访
  last_checked: null
  note: ""
verified_date: 2026-12-23
source_urls:
  - https://doi.org/10.3946/kjme.2026.219
tags:
  - 泰国
  - 全球南方
  - 负向或中性结果
  - 采纳障碍
  - 医学教育
  - 教学设计警示
status: 已更新
notion_page_id: "43e58c9276f78120a153d24684afd17e"
---

# 泰国苏兰拉里理工大学药理学自愿 AI 聊天机器人准实验：缺乏结构化教学支持导致 44.4% 学生零使用，成绩无差异且对照组投入度更高

## 教师速读卡

- **做了什么**：泰国苏兰拉里理工大学药理学课在抗菌药物大课后，给 AI 组学生开放自建的复习机器人 PharmBot（Google Apps Script + Gemini 2.5 Flash-Lite，限定学科范围、会追问、即时纠错），只发了一份书面手册和一封提醒邮件，没有课堂演示，也不计分，自愿使用 3 周。
- **效果如何**：44.4% 的学生一条消息都没发，只有 11.1% 达到最低有效使用量；两组成绩没有差异（校正均分 9.67 vs 9.80），对照组行为投入反而更高；但 AI 组满意度达 3.95/5。
- **我可以怎么试**：【推论】开放 AI 复习助手时，在课上花 10–15 分钟现场演示，让每个学生当堂问出前三个问题；再布置一个计少量平时分的小任务（如提交一次与 AI 讨论错题的记录）。
- **需要准备**：一个限定学科范围、会追问的助手（低成本模型即可）、后台使用日志、一次课堂演示。
- **最大的坑**：满意度高不等于有人在用，要看后台的真实使用数据。

## Teacher Quick Card

- **What they did**: After a lecture on antimicrobials, a pharmacology course at Suranaree University of Technology in Thailand gave the AI group a home-built review chatbot, PharmBot (Google Apps Script with Gemini 2.5 Flash-Lite, restricted to the topic, asking follow-up questions and correcting errors). Students got only a written manual and one reminder email: no in-class demo and no graded task, with voluntary use for 3 weeks.
- **What happened**: 44.4% never sent a single message, and only 11.1% reached the minimum meaningful exposure. Scores did not differ (adjusted means 9.67 vs 9.80), and the control group showed higher behavioural engagement. Yet the AI group rated satisfaction at 3.95/5.
- **Try it yourself** [Inference]: When you launch an AI review assistant, spend 10–15 minutes demonstrating it in class and have every student ask their first three questions on the spot. Add a small graded task, such as submitting one AI conversation about a mistake they made.
- **What you need**: A topic-restricted assistant that asks follow-up questions (a low-cost model is enough), usage logs, and one in-class demo.
- **Biggest pitfall**: High satisfaction does not mean anyone is using it. Check the actual usage logs.

## 基本档案（时间、地点、人员与覆盖面）

- **时间**：2025 学年第三学期，干预持续 3 周（3 小时抗菌药物大课与期中考试之间的复习窗口）；论文于 2026 年 11 月 30 日发表在 *Korean Journal of Medical Education*（38 卷 4 期，289–297 页）。
- **地点**：泰国呵叻府（Nakhon Ratchasima）·苏兰拉里理工大学医学院（Institute of Medicine, Suranaree University of Technology）。
- **人员**：一年级医学生（《MED31 1103 医学药理学与毒理学原理》课程）；研究团队为 Pimradasiri Srijiwangsa、Thapanee Roengrit、Suporn Pholwat。
- **覆盖面**：92 名注册学生由教务处按学号编入 2 个平行班，由不参与授课的第三方抛硬币随机分派（AI 组 48 人、对照组 44 人）；87 人（94.6%）完成前后测纳入分析（AI 组 45 人，男 18 女 27；对照组 42 人，男 11 女 31），并开展焦点小组访谈（3 名独立编码员，Fleiss' $kappa=0.82$）。

## 教学背景与核心痛点

抗菌药物药理学知识点繁杂、机制与临床应用联系紧密，大一医学生在听完 3 小时大课后，往往难以在 3 周内靠翻看静态讲义建立深度理解。学院专门用低成本技术自建了课程限定版 AI 复习助手 PharmBot，希望帮助学生课后自主巩固——但在“仅提供自愿访问、不做现场演示与结构化课程嵌入”的真实部署条件下，学生到底会不会用、成绩会不会涨？

## 教学与技术设计（如何设计）

- **技术架构与提示词护栏**：使用 Google Apps Script 接入 Gemini API（`gemini-2.5-flash-lite`）搭建 PharmBot，通过系统提示词做三层约束：（1）严格限定回答范围为抗菌药物药理学；（2）主动提出**追问问题**以激发分析思考；（3）提供即时纠错反馈。后台以匿名 ID 自动在 Google Sheets 记录会话数、消息数与时间戳；每周人工抽检对话日志，**未发现任何事实性错误**。
- **刻意保留“无结构化支持”的真实部署条件**：两组共同上完 3 小时抗菌药物大课后，AI 组仅在电子学习平台收到一份书面使用手册（含访问与排错说明）和 1 封提醒邮件，**没有课堂现场演示、没有结构化上手训练、也没有与成绩挂钩的必做任务**；对照组使用常规课程讲义复习。
- **评价设计**：15 题单选前后测（涵盖布鲁姆“记忆/理解”9 题与“应用/分析”6 题）、15 题学习投入量表、9 题基于技术接受模型的满意度量表、后台使用日志与焦点小组访谈。

## 实际使用方式（如何用 AI）

- **教师端**：搭建并监控 PharmBot 内容准确性，在平台发布手册与提醒，不强制干预学生日常复习。
- **学生端**：AI 组学生凭分配账号在 3 周考前窗口内完全自愿登录使用 PharmBot 复习；对照组按习惯使用讲义复习。

## 实证效果与关键数据（达到了什么效果）

- **概念理解成绩无显著差异（中性结果）**：两组基线无显著差异（$t(85)=-1.363, p=0.177$），前后测均有明显进步（AI 组 $+4.71$ 分，$d=1.25$；对照组 $+4.10$ 分，$d=1.12$）。控制前测的 ANCOVA 显示，两组后测**几乎完全没有差异**（$F(1,84)=0.049, p=0.825$，偏 $eta^2=0.001$；校正均分 AI 组 `9.67` vs 对照组 `9.80`）。按布鲁姆层次拆分，“记忆/理解”（$p=0.765$）与“应用/分析”（$p=0.557$）均无显著差异。
- **采纳严重滑坡（近半数零使用）**：45 名 AI 组学生中，**20 人（44.4%）一条消息都没发过**；25 名使用者发送消息数介于 1–81 条（中位数仅 5 条）；达到预设最低有效暴露标准（$ge 3$ 天活跃且 $ge 10$ 条消息）的仅有 **5 人（11.1%）**。低频（1–4 条）占 24.4%，中频（5–9 条）占 13.3%，高频（$ge 10$ 条）占 17.8%。
- **对照组学习投入反而显著更高**：对照组整体学习投入显著高于 AI 组（$t(83)=-2.592, p=0.011, d=-0.56$），主要由**行为投入**驱动（$d=-0.86, p<0.001$）；认知投入几乎一致。
- **高满意度与低使用率的悖论**：尽管 44.4% 的人没用，AI 组对工具的整体满意度仍高达 `3.95/5`（$d=1.38$），“接受度与未来使用意愿”最高（`4.14`），而“学习体验”最低（`3.67`）；实际使用者满意度显著高于未使用者（`4.14` vs `3.71`, $p=0.033$）。

## 意义、价值与可迁移性（意义和价值）

【出处】PharmBot 在每周抽检中没有发现事实性错误，学生满意度 3.95/5；但在“书面手册 + 1 封提醒邮件 + 自愿使用”的部署下，44.4% 的 AI 组学生一条消息都没发，只有 11.1% 达到预设的最低有效使用量，两组成绩没有差异，对照组的行为投入反而更高。【推论】与智利 UAI 案（ATC-018）对照来看，技术本身不是瓶颈，缺少结构化上手和使用引导才是；但本研究为两个班级的整群准实验，不能据此断定 AI 降低了学习投入。

- **给教师的教学设计要点**：
  1. **流程嵌入点**：【出处】AI 组只在电子学习平台收到一份书面使用手册和 1 封提醒邮件，没有现场演示或结构化上手，结果 44.4% 的学生零使用；学生访谈建议改为整个学期开放。【推论】不要只靠课后自愿使用，在课堂上安排 10–15 分钟现场演示和当堂首轮提问，先跨过“零使用”的门槛。
  2. **提示词/护栏设计**：【出处】PharmBot 用 Google Apps Script 接入轻量模型 gemini-2.5-flash-lite，系统提示词把回答限定在抗菌药物药理学范围内，要求主动追问并即时纠错；每周抽检对话日志，未发现事实性错误；系统提示词全文见论文补充材料 3。【推论】低成本模型加上清晰的学科边界提示词就能做到可用，真正欠缺的是使用脚手架。
  3. **作业与评价怎么改**：【出处】成绩用 15 道单选题前后测衡量，作者指出选择题可能难以捕捉苏格拉底式追问对高阶推理的影响。【推论】在复习窗口内加一个计少量平时分的过程性微任务，并用开放题而不只是选择题来评估效果。
  4. **避坑提醒**：【出处】AI 组整体满意度 3.95/5、未来使用意愿 4.14，但实际使用率很低；两个班级整群分派，检验力只够检测中到大效应。【推论】判断 AI 工具是否有效时，先看后台真实交互频次和有效使用比例，再看问卷好评。

## 踩坑、局限与反思

- **仅 2 个整群班级随机分派**：研究团队诚实指出，两班随机应定性为“整群随机准实验”，无法做多层模型，不能完全剥离班级混杂效应。
- **统计检验力有限**：$n=87$ 仅对中到大效应（$d ge 0.61$）具备 80% 检验力，无法排除较小效应。
- **干预周期过短**：3 周远短于文献中约 66 天的习惯养成周期，学生访谈也建议改为整学期开放。
- **评价工具局限**：15 题单选（MCQ）可能难以充分捕捉苏格拉底式追问对高阶推理和概念整合的潜在影响。

## 原始出处与核查记录

- [Korean Journal of Medical Education 原始论文（DOI: 10.3946/kjme.2026.219）](https://doi.org/10.3946/kjme.2026.219) — Srijiwangsa, P., Roengrit, T., & Pholwat, S. (2026). *Voluntary access without structured support: a quasi-experimental study of adoption barriers, engagement, and learning outcomes of an artificial intelligence chatbot among Thai medical students in pharmacology education*. Korean Journal of Medical Education, 38(4), 289–297.
- 核查记录：2026-12-22 查阅 KJME 开放获取全文，核对时间（2025 学年第三学期、3 周）、样本（92 注册、87 分析）、技术栈（Google Apps Script + gemini-2.5-flash-lite）、ANCOVA 结果（F=0.049, p=0.825）、使用率（44.4% 零使用、11.1% 达标）及投入与满意度全部数据。
- **关键数字定位**（页码为 KJME 论文 PDF 页序）：
  - 每周抽检未发现事实性错误、书面手册加 1 封提醒邮件、无现场演示：PDF 第 2–3 页。
  - 44.4% 零使用、11.1% 达到最低暴露、低中高频 24.4% / 13.3% / 17.8%：PDF 第 3、5 页。
  - 基线 t(85) = −1.363、前后测增幅 +4.71（d = 1.25）与 +4.10（d = 1.12）、ANCOVA F(1,84) = 0.049、p = 0.825、校正均分 9.67 vs 9.80、布鲁姆分层 p = 0.765 / 0.557：PDF 第 5 页。
  - 学习投入 t(83) = −2.592、p = 0.011、d = −0.56，行为投入 d = −0.86：PDF 第 5 页。
  - 满意度 3.95（d = 1.38）、4.14、3.67、使用者 4.14 vs 未使用者 3.71（p = 0.033）：PDF 第 6 页。
- 核查记录（v3 回填）：2026-12-23 重新获取原始出处，逐项定位关键数字，并为教学设计要点标注【出处】/【推论】。
