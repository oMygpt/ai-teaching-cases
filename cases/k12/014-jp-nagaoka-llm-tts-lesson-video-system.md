---
id: ATC-014
title: 日本长冈技术科学大学半自动 AI 课程视频生成系统：245 名高中生自评显示 TTS 讲授不逊于教师录音，教师审核在交付前拦截 AI 算例矛盾
title_en: "A Semi-Automated System for Generating Dialogue-Based TTS Lessons Using Large Language Models: An Exploratory Study of Educational Potential"
stage: K12
perspective: 教
ai_role: 备课与教学设计助手
deployment_mode: 机构自建或定制系统
evidence_level: 准实验或对照评估
subject: 高中探究学习与数据驱动生涯教育
country_region: 日本
location: 日本·新潟县某县立高中（具体校名出处未披露）；系统由长冈技术科学大学与早稻田大学研究团队设计并在该校实施
time_window: 2025 年 5 月 21 日、6 月 25 日、7 月 23 日（三节视频课）；论文于 2026-11-23 发表于 IEEE Access
participants: 245 名高一年级学生；长冈技术科学大学（云井玄道等）与早稻田大学研究与教学团队
scale_coverage: 1 所县立高中、245 名高一学生依次体验 3 种视频课形态；单人 TTS 问卷回收 229 份、对话 TTS 问卷回收 206 份、三形态同批回溯对比 N≤183
language: 日语（论文为英语）
source_language: 英语
institution_or_role: 长冈技术科学大学与早稻田大学研究团队、新潟县立高中
tools_models:
  - Claude 3.5 Sonnet（生成 Marp 幻灯片与讲稿）
  - Marp（Markdown 幻灯片排版）
  - Gemini TTS API（gemini-2.5-pro-preview-tts，语音合成）
stage_of_activity:
  - 备课与课件制作
  - 讲授脚本编写与审核
  - 教学视频合成
reusability: 高
subject_area: 跨学科或通用
model_era: GPT-4 级模型（2023–2024）
evidence_detail:
  sample_n: 245
  sample_unit: 学生
  duration: 3 节视频课（2025 年 5–7 月）
  implementer: 研究团队
  outcome_types:
    - 自评与满意度
  tested_without_ai: 否
  independent_evaluation: 否
practicality:
  cost_access: 需付费订阅或商业产品
  resource_level: 中
  class_size: 出处未披露
  teacher_prep: 中
unesco_cft:
  - 4.1 AI-assisted teaching
  - 3.3 Creating with AI
followup:
  status: 未回访
  last_checked: null
  note: ""
verified_date: 2026-12-23
source_urls:
  - https://doi.org/10.1109/ACCESS.2026.3756639
  - https://www.nagaokaut.ac.jp/e/news/riac/20261217_4890.html
tags:
  - 日本
  - 备课减负
  - 视频课生成
  - 人机协同审核
  - 语音合成
  - 高中
status: 已更新
notion_page_id: "43e58c9276f781d68a52fb77ccee6837"
---

# 日本长冈技术科学大学半自动 AI 课程视频生成系统：245 名高中生自评显示 TTS 讲授不逊于教师录音，教师审核在交付前拦截 AI 算例矛盾

## 教师速读卡

- **做了什么**：长冈技术科学大学团队用 Claude 3.5 Sonnet 把教材生成 Marp 幻灯片和讲稿，再用 Gemini TTS 合成语音视频课；第 1、2 阶段后各设一道教师审核关卡。一所县立高中的 245 名高一学生依次看了教师录音版、单人 TTS 版和“专家—新手”对话 TTS 版。
- **效果如何**：学生自评的 4 项核心体验指标上，TTS 版与教师录音版等效（等效边界 ±0.5 分）；对话版让学生更相信自己懂了，但音质评分更低、外在认知负荷更高。教师审核拦下了一个前后矛盾的 AI 算例。没有测验知识掌握。
- **我可以怎么试**：【推论】用 AI 把讲义转成幻灯片和讲稿，自己逐页核对算例和数据，连续试听一遍删掉重复的过渡语，再合成语音，做成课前预习或复习微课。
- **需要准备**：可调用的大模型和 TTS 服务、一份固定的排版与讲稿结构模板、留给审核和试听的时间。
- **最大的坑**：AI 算例会自相矛盾（先说 4 家店都在 10 分钟步行内，表格里又写 15 分钟），不审核就交付会直接教错；“双人对话”形式不一定更好。

## Teacher Quick Card

- **What they did**: A Nagaoka University of Technology team used Claude 3.5 Sonnet to turn textbook material into Marp slides and narration scripts, then Gemini TTS to produce narrated video lessons, with a mandatory teacher review after stages 1 and 2. 245 first-year students at a Japanese prefectural high school watched a teacher-recorded lesson, a single-speaker TTS lesson and an "expert–novice" dialogue TTS lesson.
- **What happened**: On four self-reported core experience measures, the TTS lessons were equivalent to the teacher recording (equivalence bound ±0.5 points). The dialogue version raised students' confidence that they understood, but got lower audio-quality ratings and higher extraneous cognitive load. Teacher review caught a self-contradictory AI-generated worked example. Knowledge gains were not tested.
- **Try it yourself** [Inference]: Have AI turn your notes into slides and a script, check every worked example and number yourself, listen through once and cut repetitive transitions, then synthesise the audio as a pre-class or revision micro-lesson.
- **What you need**: Access to an LLM and a TTS service, a fixed layout and script template, and time for review and a test listen.
- **Biggest pitfall**: AI worked examples can contradict themselves (all four shops "within a 10-minute walk", then one listed at 15 minutes in the table). Without review you teach an error, and the "dialogue" format is not automatically better.

## 基本档案（时间、地点、人员与覆盖面）

- **时间**：三节课堂视频实验分别于 2025 年 5 月 21 日（教师人声录音对照课）、2025 年 6 月 25 日（单人 TTS 视频课）、2025 年 7 月 23 日（双人对话 TTS 视频课）实施；论文于 2026 年 11 月 23 日发表在 *IEEE Access*，长冈技术科学大学于 2026 年 12 月 17 日发布研究新闻稿。
- **地点**：日本新潟县某县立高中（论文按匿名惯例未披露具体校名）；系统研发与课程交付团队来自长冈技术科学大学（新潟县长冈市）与早稻田大学（东京都）。
- **人员**：245 名高一年级学生；研发与授课团队为云井玄道（Gendo Kumoi）、渡边文惠（Fumie Watanabe）、须子统太（Tota Suko）等。
- **覆盖面**：1 所高中、245 名高一学生在教室观看 3 种形态的教学视频（时长分别为 20 分 17 秒、41 分 47 秒、22 分 14 秒）；单人 TTS 课后匿名问卷回收 $N=229$，对话 TTS 课后匿名问卷回收 $N=206$，其中在第二次问卷中对三种视频课作同批回溯对比的有效作答为 $N le 183$。

## 教学背景与核心痛点

录制高质量的课前预习、补习或翻转课堂教学视频需要大量时间与录音剪辑技能，是中学与高校教师推进视频化教学的主要门槛。市面上“一键全自动生成”的 AI 课件工具又往往缺乏教学法细节与事实可靠性，直接给学生看风险很高。研究团队希望打造一套“人在回路（human-in-the-loop）”的半自动课程视频生成工作流：把繁琐的排版、口语化讲稿改写和录音合成交给 AI，但把事实核查与教学把关牢牢留在教师手里。

## 教学与技术设计（如何设计）

- **教学流程嵌入点**：嵌在**教师课前备课与微课/视频课制作环节**。整套工作流分三阶段，在第一阶段和第二阶段后均设置强制性的“教师人工审核（Human Feedback）”关卡，确认无误后才进入最终音视频合成。
- **提示词与三阶段架构**：
  1. **阶段 1（结构化幻灯片生成）**：输入教材章节或讲义等非结构化文本，用单一综合提示词驱动 Claude 3.5 Sonnet 输出 Marp（Markdown）格式幻灯片，提示词严格规定 YAML 主题配置、分页与标题层级、双栏/重点框/公式/图表尺寸规范、6 色主题配色以及“每页只传达一个核心信息”的最佳实践。随后教师执行**人工审核 1**：核查事实、理顺教学逻辑、补充图表。
  2. **阶段 2（面向听觉优化的讲稿生成）**：由 LLM 为每页幻灯片生成适合语音朗读的讲稿（避免书面语造成 TTS 生硬），支持两种教学模式——**单人讲授模式**（按“开场→导入→主体→强化→确认→总结→收尾”结构化推进，显式加入“重要的是……”等强调词）与**专家—新手对话模式**（基于认知学徒理论，设定“专家”负责准确讲解、“新手”代表学习者提出基础疑问并复述确认理解）。随后教师执行**人工审核 2**：核查准确性、清晰度与听觉流畅度。
  3. **阶段 3（语音合成与视频整合）**：调用 Gemini TTS API（`gemini-2.5-pro-preview-tts`）配合提示词控制说话人音色与节奏，将音频与 Marp 幻灯片自动合成为教学视频。
- **人机边界与教师审核清单（7 项标准）**：研究团队完整留存了生成日志、原始输出与最终交付版本。两节课共经历 5 轮审核、发出 12 条修改指令并直接修改文件，从中提炼出教师实际执行的 7 项审核标准——其中特别包含**“跨页听觉去重”**（看幻灯片时重复的开场句可跳过，但听音频流时无法跳过，教师为此做了 3 处纯音频删改，不改幻灯片文字）。

## 实际使用方式（如何用 AI）

- **教师端**：在高中探究学习课程（“基于生成式 AI 的数据驱动生涯教育”）备课中，按“输入讲义→LLM 生成 Marp 课件→教师审核改定→LLM 生成单人/对话讲稿→教师审核去错去重→Gemini TTS 合成视频”的流程制作 6 月 25 日（主题：生成式 AI 的工作原理）与 7 月 23 日（主题：数据驱动决策框架）两节视频课；5 月 21 日对照课由人类教师亲自录音。
- **学生端**：245 名高一学生在各自班级教室统一观看三节视频课，并在两节 AI 生成视频课后匿名填写基于 ARCS 动机模型、认知负荷理论与学习投入理论的 5 分制问卷。

## 实证效果与关键数据（达到了什么效果）

- **RQ1（TTS 语音是否劣化学习体验）**：在同批学生对三种视频形态的回溯对比（Friedman 检验，$N le 183$）中，4 项核心指标均未出现显著差异，Kendall 协调系数全部不超过 `0.011`。双单侧等效性检验（TOST，等效边界 $Delta = pm 0.5$ 分）全部通过，证明在测试范围内，AI 合成语音在学生体验上**不逊于教师录音**。学生认为合成语音清晰稳定，而人类教师声音胜在即兴表达与表现力。
- **RQ2（双人对话模式 vs 单人讲授模式）**：跨两次匿名问卷（$N=229$ vs $N=206$）做 12 项主要指标比较并经 Benjamini–Hochberg 校正，9 项无显著差异，对话模式并未展现全面优势；差异出现在 3 项指标且方向相反：对话模式的学生在**“相信自己理解了核心内容”的信心感更高**（$r=+0.130$），但对**音频质量的评分更低**（$r=-0.182$），且报告了**更高的外在认知负荷**（$r=+0.171$）。
- **RQ3（教师审核究竟拦住了什么）**：在数据驱动决策课的案例中，LLM 生成了一个“选择在哪里买饮料”的算例——先设定“步行 10 分钟以内”为门槛并宣称 4 家候选店全部满足，却在紧接着的对比表格里把其中一家写成“步行 15 分钟”，随后讲稿又以“不满足步行门槛”为由淘汰了这家店。教师在交付前发现了这处内部自相矛盾并修正了表格数据与淘汰理由。

## 意义、价值与可迁移性（意义和价值）

【出处】在一所日本高中的三节视频课中，学生对 AI 合成语音视频课的自评体验与教师录音版等效，双人对话形式并未带来全面优势；教师审核在交付前拦下了 AI 生成的算例矛盾。【推论】用 LLM + TTS 半自动制作视频课有望减轻教师录音与排版负担，但这项研究没有测量教师工时，也没有测量学生的知识掌握。

- **给教师的教学设计要点**：
  1. **流程嵌入点**：【出处】工作流分三阶段（幻灯片 → 面向听觉的讲稿 → 语音与视频合成），第一、二阶段后各设一道强制性的教师人工审核关卡。【推论】最适合用于课前预习微课、概念导入视频和复习补课视频，把课堂时间留给互动与答疑。
  2. **提示词/护栏设计**：【出处】提示词固定了 Marp 排版规则（每页只传达一个核心信息、图表与配色规范）和讲稿结构；教师审核中提炼出 7 项标准，其中包括“跨页听觉去重”；教师在交付前发现并修正了 AI 算例的内部矛盾。【推论】交付前专门做一遍“算例与数据一致性核查”，并完整试听一遍。
  3. **作业与评价怎么改**：【出处】研究只使用学生自评问卷，没有测验实际知识掌握。【推论】视频课之后安排当堂练习或小测，检验学生是否真的理解，不能只看满意度。
  4. **避坑提醒**：【出处】12 项指标中 9 项无差异；对话模式提高了学生“自认为理解了”的信心，但音质评分更低、外在认知负荷更高。【推论】结构清晰、概念密集的模块优先用单人讲授模式。

## 踩坑、局限与反思

- **无学习成绩后测**：评价全部基于学生自评问卷，未测验实际知识掌握度。
- **混杂变量无法完全剥离**：三节课的实施顺序固定、教学内容不同，且视频时长差异显著（单人 TTS 41 分 47 秒，约为另外两节 20–22 分钟的两倍），研究团队明确声明不主张严格因果结论。
- **匿名问卷无法个人配对**：单人 TTS 与对话 TTS 的两次问卷无法按学生个体匹配，只能作探索性跨期比较。
- **单校样本**：仅在一所日本县立高中实施，跨校与跨语种适用性仍待验证。

## 原始出处与核查记录

- [IEEE Access 原始论文（DOI: 10.1109/ACCESS.2026.3756639）](https://doi.org/10.1109/ACCESS.2026.3756639) — Kumoi, G., Watanabe, F., Suko, T., Ishida, T., & Kuma, Y. (2026). *A Semi-Automated System for Generating Dialogue-Based TTS Lessons Using Large Language Models: An Exploratory Study of Educational Potential*. IEEE Access.
- [长冈技术科学大学官方研究新闻稿（2026-12-17）](https://www.nagaokaut.ac.jp/e/news/riac/20261217_4890.html)
- 核查记录：2026-12-22 查阅 IEEE Access 开放获取全文与大学官方新闻稿，核对日期、样本量（N=245、229、206、≤183）、工具栈（Claude 3.5 Sonnet + Marp + Gemini TTS）、三节视频时长及 RQ1–RQ3 统计结果。
- **关键数字定位**：
  - 245 名高中生、准实验、三种视频形态、4 项核心指标无显著差异且等效边界 ±0.5 分、12 项中 9 项无差异、对话模式信心更高但音质更低且外在认知负荷更高、7 项审核标准、算例内部矛盾在交付前被修正、仅为学生自评且三节课内容/顺序/时长不同、单校样本：长冈技术科学大学新闻稿（2026-12-17）正文。
  - Kendall 协调系数 ≤ 0.011、r = +0.130 / −0.182 / +0.171、问卷 N = 229 / 206 / ≤183、单人 TTS 视频 41 分 47 秒、三节课日期：已人工核对（2026-12-23），准确。依据 IEEE Access 正式发表版 PDF（arnumber 11810626，另与 arXiv:2607.12235 对照）：三节课日期“May 21, 2025 / June 25, 2025 / July 23, 2025”（第 III 节）；“The running times of the three videos were 20 min 17 s (instructor voice), 41 min 47 s (single TTS), and 22 min 14 s (dialogue TTS)”；问卷“yielding 229 (response rate 93.5%) and 206 (response rate 84.1%) valid responses”；分析框架“within-subject core analysis … (direct comparison by the same respondents, N ≤ 183)”，表 5 各指标 N 为 182、183、183、183；RQ1“Kendall’s coefficient of concordance … did not exceed .011 on any metric”，表 5 的 W 为 .001、.005、.004、.011；RQ2 表 6 及正文：信心 r = +.130、音质 r = −.182、外在认知负荷 r = +.171。
- 核查记录（v3 回填）：2026-12-23 重新获取原始出处，逐项定位关键数字，并为教学设计要点标注【出处】/【推论】。
- 人工核对记录：2026-12-23 取得 IEEE Access 正式发表版全文 PDF 并逐项定位，原先标“待人工核对”的条目均已确认，数字不变。
