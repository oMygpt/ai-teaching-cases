---
id: ATC-010
title: 安徽医科大学五年级医学生用定制 GPT 模拟病人进行问诊训练：随机对照试验显示训练后结构化临床考核成绩显著高于教师扮演病人的传统角色扮演组
title_en: "Feasibility study of using GPT for history-taking training in medical education: a randomized clinical trial (Wang et al., BMC Medical Education, 2025)"
stage: 高校
perspective: 教与学
ai_role: 情景模拟与角色扮演
deployment_mode: 机构自建或定制系统
evidence_level: 随机对照试验（RCT）
subject: 医学诊断学·病史采集（问诊）
country_region: 中国
location: 中国·安徽省·安徽医科大学（伦理审批单位为安徽医科大学第二附属医院）
time_window: 定制 GPT 于 2024 年 10 月开发；训练为每周 3 次、连续 4 周，具体实施日期出处未披露；论文 2025-07-10 发表
participants: 安徽医科大学五年级医学生 56 名；扮演模拟病人并提供反馈的临床技能教师；两名资深临床医生负责审核 GPT 输出；两名对分组不知情的临床教师担任考核评分员
scale_coverage: 56 名学生，GPT 组与对照组各 28 名；每周 3 次、每次 30 分钟、连续 4 周
language: 英语（论文语言；学生与 GPT 互动所用语言出处未单独说明）
source_language: 英语
institution_or_role: 安徽医科大学研究团队
tools_models:
  - 基于 OpenAI ChatGPT GPTs 平台定制的 GPT（平台默认使用当时可用的 GPT-4 系列模型）
  - 自动语音识别与语音合成（支持语音对话）
stage_of_activity:
  - 临床问诊技能训练
  - 模拟病人对话
  - 训练后结构化反馈
  - 客观结构化临床考试（OSCE）
reusability: 中
subject_area: 医学与健康
model_era: GPT-4 级模型（2023–2024）
evidence_detail:
  sample_n: 56
  sample_unit: 学生
  duration: 4 周（每周 3 次、每次 30 分钟）
  implementer: 研究者兼任课教师
  outcome_types:
    - 表现性评估
    - 自评与满意度
  tested_without_ai: 是
  independent_evaluation: 否
practicality:
  cost_access: 需付费订阅或商业产品
  resource_level: 中
  class_size: 小班（≤30 人）
  teacher_prep: 高
unesco_cft:
  - 4.2 AI–pedagogy integration
  - 3.3 Creating with AI
followup:
  status: 未回访
  last_checked: null
  note: ""
verified_date: 2026-12-23
source_urls:
  - https://link.springer.com/article/10.1186/s12909-025-07614-9
tags:
  - 医学教育
  - 模拟病人
  - 问诊训练
  - 随机对照试验
  - 即时反馈
  - 中国高校
status: 已更新
notion_page_id: "43e58c9276f781598f11c55042c29234"
---

# 安徽医科大学五年级医学生用定制 GPT 模拟病人进行问诊训练：随机对照试验显示训练后结构化临床考核成绩显著高于教师扮演病人的传统角色扮演组

## 教师速读卡

- **做了什么**：安徽医科大学 56 名五年级医学生随机分两组练问诊：一组和定制 GPT 扮演的病人语音对话（上传了教材和病历规范），每次结束后按四个维度自动给反馈；另一组由临床技能教师扮演病人并给同样框架的反馈。每周 3 次、每次 30 分钟，共 4 周。
- **效果如何**：训练后结构化临床考核 GPT 组 86.79 分，教师角色扮演组 73.64 分（Cohen's d = 2.57）；GPT 组学习热情和满意度也更高。样本小、单中心。
- **我可以怎么试**：【推论】把病例要点、病人性格和“不主动透露信息”的规则写进自定义 GPT，让学生课后随时练；先请一两位资深同事试玩并纠错，再沿用你现有的评分量表给反馈。
- **需要准备**：权威教材和规范作为知识来源、一套评分框架、资深教师审核对话（本研究由两名资深临床医生逐条审核并迭代提示词）。
- **最大的坑**：AI 病人没有表情、眼神、手势等非语言线索，可能放大了它相对真人模拟的优势；评分者之间没有计算正式信度。

## Teacher Quick Card

- **What they did**: Fifty-six fifth-year medical students at Anhui Medical University were randomised to practise history-taking either by voice with a custom GPT acting as the patient (loaded with textbooks and records standards, giving automatic four-dimension feedback after each session) or with clinical-skills teachers role-playing patients and giving feedback on the same framework. Three 30-minute sessions a week for 4 weeks.
- **What happened**: On the post-training structured clinical exam, the GPT group scored 86.79 versus 73.64 for teacher role-play (Cohen's d = 2.57), and reported higher enthusiasm and satisfaction. The sample was small and single-site.
- **Try it yourself** [Inference]: Write the case details, the patient's personality and a "don't volunteer information" rule into a custom GPT so students can practise any time. Have one or two senior colleagues test and correct it first, and reuse your existing rubric for feedback.
- **What you need**: Authoritative textbooks and standards as the knowledge source, a scoring framework, and expert review of the dialogues. Here two senior clinicians reviewed every output and iterated the prompt.
- **Biggest pitfall**: The AI patient had no facial expressions, eye contact or gestures, which may have inflated its advantage over human role-play, and no formal inter-rater reliability was computed.

## 基本档案（时间、地点、人员与覆盖面）

- **时间**：用于训练的定制 GPT 于 2024 年 10 月在 ChatGPT GPTs 平台上开发；训练持续 4 周，具体实施日期出处未披露；论文 2025 年 7 月 10 日发表于 *BMC Medical Education* 25:1030。
- **地点**：中国安徽省，安徽医科大学；单中心研究。
- **人员**：五年级医学生；对照组中由经验丰富的临床技能教师扮演模拟病人；两名资深临床医生审核 GPT 生成的对话和反馈；两名对分组不知情的临床教师评分。
- **覆盖面**：56 名学生随机分为两组，每组 28 名；每周 3 次、每次 30 分钟、连续 4 周。

## 教学背景与核心痛点

- 传统面对面问诊训练有效，但资源消耗大、成本高，难以大规模标准化；学生进入临床实习前很少有机会练习直接询问病人。
- 病史采集是临床能力的基础，但结构化问诊训练尚未用 GPT 驱动的模拟进行严格评估。
- 参与学生此前只接受过课堂讲授和有限的模拟练习，没有持续的真实病人问诊经验，也没有参加过正式的模拟病人项目。

## 教学与技术设计（如何设计）

- **定制 GPT**：研究团队在 ChatGPT GPTs 平台上创建私有 GPT，通过 Knowledge 工具上传《内科学》第 10 版、《诊断学》（中国）第 9 版的部分章节以及国家病历书写规范；通过系统级指令定义病人角色、沟通方式和回答边界。没有进行模型微调，完全通过提示词工程塑造 GPT 行为。
- **模拟真实性**：GPT 会生成模糊表述、跑题回答和频繁转换话题等真实病人反应；系统被**有意限制**提供过于直接或详尽的信息，要求学生主动询问和综合信息。
- **质量审核**：两名资深临床医生人工审核所有 GPT 生成的病人对话和反馈，检查临床错误、不当术语、逻辑不一致或不真实的病人行为，并通过反复修改提示词纠正；还邀请医学生志愿者进行试点测试并反馈。
- **反馈机制**：每次模拟问诊后，学生可以把自己的表现与预设的参考病史对照，并获得关于提问完整性和逻辑性的自动反馈；书面反馈报告遵循固定的四维度评分框架——病史完整性、临床推理/逻辑流程、沟通、职业行为，同时针对个人表现给出具体意见。
- **对照组**：由临床技能教师扮演模拟病人；试验前教师参加校准工作坊，排练相同的病例要点、询问线索和情绪基调；每次问诊后按相同的四维度框架提供结构化反馈。
- **随机化**：由独立研究者用 SPSS 生成 1:1 随机序列，使用按顺序编号的不透明密封信封隐藏分配。

## 实际使用方式（如何用 AI）

- GPT 组学生与 AI 生成的病人互动，每次 30 分钟，病例来自常见内外科疾病情景库（如胸痛、呼吸困难、腹痛、甲状腺功能障碍）。
- 学生可以**语音或文字**提问；GPT 的回答以合成语音播放，同时在屏幕上显示文字。
- 每次问诊结束后，系统生成书面反馈报告。
- 每次课自定进度；多数学生每次完成 2–3 个问诊；到第 3 周已掌握核心项目的学生可以省略重复的筛查性问题，在相同时间内练习 3–5 个病例。两组适用相同的进度规则和病例库。

## 实证效果与关键数据（达到了什么效果）

- **基线**：训练前两组结构化临床考核成绩无显著差异（57.39 ± 11.14 vs 54.68 ± 10.33，P = 0.349）。
- **主要结果**：训练后 GPT 组结构化临床考核成绩为 **86.79 ± 5.46**，对照组为 **73.64 ± 4.76**（P < 0.001），Cohen's d = **2.57**。考核总分 100 分，包括病史采集（30 分）、临床推理（30 分）、沟通技能（20 分）、职业行为（20 分）。
- **次要结果**：GPT 组学生报告更高的学习热情、更强的自主学习动机和更好的沟通反馈能力（P < 0.05）；满意度调查中，GPT 组在接触疾病的多样性、易用性和向同伴推荐的可能性上评分更高（P < 0.05）。
- 讨论部分提到，GPT 组学生在训练中报告的焦虑水平较低。
- 定性反馈中，许多学生强调可以“随时练习并马上得到有用的建议”。

## 意义、价值与可迁移性（意义和价值）

- **价值**：展示了用定制 GPT 扮演标准化病人、并在每次训练后给出结构化反馈的做法，可以在问诊训练中作为教师角色扮演的替代或补充，提供更多练习机会和即时反馈。
- **作者分析的原因**：学生可以按需调整难度和病例类型；GPT 训练没有等待教师切换角色或准备反馈的时间；学生因不被教师评判而焦虑较低；反馈在模拟结束后几秒内给出。
- **可复制前提**：上传权威教材和规范作为知识来源；由临床专家审核并迭代提示词；使用与对照一致的评分框架。
- **适用边界**：作者指出，参与者处于刚开始首次持续临床轮转的阶段，与其他国家进入核心临床轮转前的学习者具有可比性；但在推广前仍需更大样本、多中心和长期效果研究。
- **给教师的教学设计要点**：
  1. **流程嵌入点**：【出处】定制 GPT 用于课后按需的问诊练习，每次结束后学生把自己的表现与预设参考病史对照，并获得书面反馈；作者建议结合虚拟形象、采用“先 GPT 后标准化病人”的顺序训练，或把 AI 语音互动嵌入 OSCE。
  2. **提示词/护栏设计**：【出处】通过 Knowledge 上传《内科学》《诊断学》部分章节和国家病历书写规范，用系统指令定义病人角色、沟通方式和回答边界，并有意限制它提供过于直接或详尽的信息；两名资深临床医生审核所有输出，通过反复修改提示词纠错；没有做模型微调。
  3. **作业与评价怎么改**：【出处】反馈遵循固定的四维度框架（病史完整性、临床推理/逻辑、沟通、职业行为），与对照组教师反馈使用同一框架；效果用不使用 GPT 的结构化临床考核衡量，评分员对分组不知情。【推论】让 AI 反馈直接沿用课程已有的评分量表，学生更容易把练习和考核对上。
  4. **避坑提醒**：【出处】缺少非语言线索可能降低沟通复杂度、放大 GPT 组优势；提示词工程不能让模型从新的互动中学习；样本小、单中心、随访短，评分者间信度未正式计算。

## 踩坑、局限与反思

- **缺少非语言线索**：系统支持语音对话，但无法呈现面部表情、眼神交流或手势等视觉非语言行为，可能降低了沟通复杂度，并部分放大 GPT 组相对传统角色扮演的优势。作者建议结合虚拟形象、安排“先 GPT 后标准化病人”的顺序训练，或把 AI 语音互动嵌入 OSCE。
- **依赖高质量内容**：系统高度依赖大量高质量医学教育内容来生成真实情景。
- **不能自适应学习**：提示词工程不能让模型从新的互动中动态学习，限制了可扩展性和自适应能力。
- **研究局限**：样本较小、单中心；随访时间短，未评估长期效果；评分员经过校准，但没有计算正式的评分者间信度指标，不能排除评分差异。

## 原始出处与核查记录

- [BMC Medical Education：Feasibility study of using GPT for history-taking training in medical education: a randomized clinical trial](https://link.springer.com/article/10.1186/s12909-025-07614-9)
- 文献：Wang, Z. et al. (2025). *BMC Medical Education*, 25, 1030. DOI: 10.1186/s12909-025-07614-9
- 核查记录：2026-12-22 读取论文全文，核对机构、样本、GPT 设计、训练流程、结果与局限；链接可访问。
- **关键数字定位**（BMC Medical Education 论文，PMC 全文版，按小节定位）：
  - 基线 57.39 ± 11.14 vs 54.68 ± 10.33（P = 0.349）、训练后 86.79 ± 5.46 vs 73.64 ± 4.76、Cohen's d = 2.57：「Comparison of structured clinical examination scores」小节。
  - Knowledge 上传教材与规范、提示词工程、专家审核：「Development and testing of the GPT model」小节；四维度反馈框架：「Study procedure」小节；密封信封随机化：「Randomization」小节。
  - 缺少非语言线索：「Disadvantages of GPT teaching methods」小节；未计算评分者间信度：「Study limitations」小节。
- 核查记录（v3 回填）：2026-12-23 重新获取原始出处，逐项定位关键数字，并为教学设计要点标注【出处】/【推论】。
