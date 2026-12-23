---
id: ATC-006
title: 哈佛 CS50（含大规模开放在线课程）的 AI 助教 CS50 Duck：从“直接给答案”到像人类助教一样引导，以及教学团队的持续评估改进
title_en: "Improving AI in CS50: Leveraging Human Feedback for Better Learning (Liu et al., SIGCSE TS 2025)"
stage: 终身学习
perspective: 教与学
ai_role: 助教与答疑分流
deployment_mode: 机构自建或定制系统
evidence_level: 大规模运行数据分析
subject: 编程（计算机科学入门）
country_region: 美国
location: 美国·马萨诸塞州剑桥·哈佛大学 CS50 课程（同时面向校内学生与通过开放在线课程自学的全球学习者）
time_window: 2023 年开发部署（夏季 70 名学生测试，秋季扩展）；运行数据截至 2024 年 11 月中旬；助教评估在 2024 年夏与 2024 年秋；论文发表于 SIGCSE TS 2025
participants: 哈佛校内学生与开放在线课程的全球学习者；CS50 助教（含哈佛和耶鲁的在任助教）；CS50 课程团队（David J. Malan 等）
scale_coverage: 截至 2024 年 11 月中旬约 211,000 名学生使用过 duck，累计 1,000 万次提问；2024 年夏 29 名助教完成 1,309 次比较，2024 年秋 72 名助教完成 480 次比较
language: 英语
source_language: 英语
institution_or_role: 哈佛大学 CS50 课程团队（David J. Malan 等）；CS50 同时面向校内学生与通过开放在线课程自学的全球学习者
tools_models:
  - CS50 Duck（CS50.ai 后端）
  - GPT-4 / GPT-4o / GPT-4o-mini（含微调）
  - 检索增强生成（RAG，基于课程讲义字幕）
  - Ed 讨论区上的 duck、VS Code 代码解释与风格建议扩展
stage_of_activity:
  - 编程答疑
  - 调试引导
  - 代码解释与风格建议
  - AI 助教质量评估与迭代
reusability: 高
subject_area: 计算机与编程
model_era: GPT-4 级模型（2023–2024）
evidence_detail:
  sample_n: 211000
  sample_unit: 学生（使用者）
  duration: 2023 年至 2024 年 11 月
  implementer: 研究者兼任课教师
  outcome_types:
    - 行为与使用数据
    - 作品质量评分
  tested_without_ai: 否
  independent_evaluation: 否
practicality:
  cost_access: 需机构平台或定制开发
  resource_level: 高
  class_size: 大规模开放课程
  teacher_prep: 高
unesco_cft:
  - 4.2 AI–pedagogy integration
  - 3.3 Creating with AI
  - 5.2 AI to enhance organizational learning
followup:
  status: 未回访
  last_checked: null
  note: ""
verified_date: 2026-12-23
source_urls:
  - https://cs.harvard.edu/malan/publications/fp0627-liu.pdf
  - https://seas.harvard.edu/news/quacking-computer-programming
  - https://cs50.ai/
tags:
  - AI助教
  - 编程学习
  - 开放在线课程
  - 提示词
  - 微调
  - 人在回路评估
  - 直接给答案
status: 已更新
notion_page_id: "43e58c9276f781e3ac87d016cb0c6c84"
---

# 哈佛 CS50（含大规模开放在线课程）的 AI 助教 CS50 Duck：从“直接给答案”到像人类助教一样引导，以及教学团队的持续评估改进

## 教师速读卡

- **做了什么**：哈佛 CS50（含开放在线课程）为学生提供全天候 AI 助教 CS50 Duck，设定教学护栏“引导而不代答”，并用检索增强（RAG）基于课程讲义回答；截至 2024 年 11 月约 21.1 万名学生用过，累计 1,000 万次提问。
- **效果如何**：分析发现 22% 的回复含代码块，换用 GPT-4o 后代码块反而增多；团队让助教对新旧回答做成对比较，约 60% 的情况下助教更偏好少样本提示版或微调版。论文没有报告学生成绩变化。
- **我可以怎么试**：【推论】每月抽 20–50 条真实学生提问，让两三位助教或同事比较 AI 回答“是在引导还是在代答”，据此修改提示词；每次换模型都重测一遍。
- **需要准备**：可记录对话的平台、熟悉课程的助教、几十条高质量师生对话示例；论文报告人均成本约每生每年 1.50 美元。
- **最大的坑**：系统提示词写得太长（近 1,000 token）时规则会被“稀释”，AI 仍会给出稍改即可交的答案；模型升级可能悄悄让行为退步。

## Teacher Quick Card

- **What they did**: Harvard's CS50 (including its open online course) gives students a 24/7 AI teaching assistant, the CS50 Duck, with pedagogical guardrails ("guide, don't solve") and retrieval over lecture transcripts. By mid-November 2024 about 211,000 students had used it, asking 10 million questions.
- **What happened**: 22% of responses contained code blocks, and switching to GPT-4o unexpectedly increased this. Teaching assistants compared old and new responses side by side and preferred the few-shot or fine-tuned versions about 60% of the time. The paper reports no student achievement outcomes.
- **Try it yourself** [Inference]: Each month, sample 20–50 real student questions and have two or three TAs or colleagues judge whether the AI guides or gives away the answer, then revise your prompt. Re-test whenever the model changes.
- **What you need**: A platform that logs conversations, TAs who know the course, and a few dozen high-quality tutor–student dialogue examples. The paper reports an average cost of about USD 1.50 per student per year.
- **Biggest pitfall**: Long system prompts (close to 1,000 tokens) "dilute" the rules, so the AI still produced near-complete solutions, and a model upgrade can silently make behaviour worse.

## 基本档案（时间、地点、人员与覆盖面）

- **时间**：2023 年开发并部署，夏季先在 70 名学生中测试，随后扩展到 2023 年秋季数百名校内学生和数千名在线学习者；运行数据分析截至 2024 年 11 月中旬；助教人工评估分别在 2024 年夏和 2024 年秋；论文发表于 SIGCSE TS 2025。
- **地点**：美国马萨诸塞州剑桥，哈佛大学 CS50；开放在线课程面向全球学习者。
- **人员**：校内学生与开放在线课程学习者；参与评估的 CS50 助教；课程团队（David J. Malan 等）。
- **覆盖面**：截至 2024 年 11 月中旬，约 211,000 名学生使用过 duck，累计处理 1,000 万次提问，平均每名学生每年成本约 1.50 美元。开放在线课程的学习者多为自主安排进度的自学编程者，因此本案例归入“终身学习”，同时也覆盖高校课程场景。

## 教学背景与核心痛点

- CS50 团队于 2023 年开发并部署了一套基于大语言模型的 AI 工具，为学生提供 7×24 小时的交互式帮助，目标是接近 1:1 的师生比。其中包括 AI 聊天助教 **CS50 Duck**、Ed 讨论区上的 duck，以及两个用于解释代码片段和提出风格建议的 VS Code 扩展。
- 课程的教学目标是像优秀的人类助教（TF）一样，通过互动引导学生自己解决问题，而不是直接给答案。
- 2023 年的反馈是积极的：75% 的学生经常使用这些工具，94% 认为它们有帮助且有效。

## 教学与技术设计（如何设计）

- **系统构成**：CS50 Duck 由 Web 服务 CS50.ai 把学生消息转发给托管在 Azure 上的模型，并加入教学“护栏”，要求回答提供建设性反馈和引导；使用 RAG 处理课程讲义字幕并存入向量数据库，以减少错误或编造的回答。
- **发现的问题**（基于 1,000 万条对话的分析）：
  - **指令稀释（instruction dilution）**：系统提示词接近 1,000 个 token、过于冗长时，模型难以遵守其中的规则。尽管被要求不要直接给出作业解答，工具仍经常生成稍作修改就能成为完整答案的示例。
  - 约 **210 万条**回复（全部交互的 **22%**）包含代码块；按对话计，约 130 万段对话中有约 63.5 万段（**48%**）涉及代码生成。
  - 底层模型从 GPT-4 换成 GPT-4o 后，代码块出现频率意外上升：消息层面从 20% 升至 25%，对话层面从 44% 升至 56%。
  - **教学风格不当**：模型常用 “here’s an [example]”（约 190 万次）、“here’s how you can [verb]”（约 21 万次）这类直接给出做法的表述，而人类助教更可能提出引导性问题。
- **改进方法**：
  - 建立 AI 系统评估平台，由助教对同一学生提问的两个模型回答做成对比较（单轮与多轮两种），并可写评语；单轮评估还可用另一个模型自动评分，以扩大评估规模。
  - 少样本提示（在系统提示中加入示例对话）与微调：构建了 50 个精心挑选的学生—助教对话示例（其中 7 个为多轮），用于让模型模仿理想的教学行为。

## 实际使用方式（如何用 AI）

- **学生端**：学生在课程中 7×24 小时向 CS50 Duck 提问或寻求调试帮助；也可以使用 Ed 讨论区上的 duck，以及解释代码和提出风格建议的 VS Code 扩展。
- **助教端**：助教参与 AI 回答质量的成对比较评估，为提示词和微调提供改进依据。
- **传统答疑**：学生可以在深夜或周末获得帮助；哈佛 SEAS 的报道中，Malan 表示这确实减少了 office hours 的出勤和问答平台上的提问，但传统答疑形式仍然保留给偏好它们的学生。

## 实证效果与关键数据（达到了什么效果）

- **运行规模**：约 211,000 名学生、1,000 万次提问；但 22% 的回复包含代码块（见上文问题分析）。
- **助教人工评估（2024 年夏）**：用 50 个历史学生提问比较原系统提示 V0 与更强调引导式提问的 V1。29 名助教参与，共完成 1,309 次比较。总体看 V0 与 V1 各有偏好；有两个学期以上经验的助教更倾向于 V1（例如在“生成代码”类问题上 58% 偏好 V1）。
- **多轮评估（2024 年秋）**：比较原版 V0、少样本提示版 V2、微调版 V3（均基于 GPT-4o-mini）。哈佛和耶鲁的 72 名在任助教参与（其中 40 名为返聘助教），共 480 次比较。助教在约 **60%** 的情况下更偏好 V2 或 V3 生成的对话而非 V0；Elo 评分中 V0 最低，其 95% 置信区间与 V2、V3 不重叠，V3 略高于 V2 但置信区间重叠。
- **助教评语举例**：“[V2] 真的让我跟它对话，并自己把问题想出来”；“[V3] 会尝试带学生逐步看代码，比 [V0] 稍好，因为 [V0] 一次透露太多信息。”

## 意义、价值与可迁移性（意义和价值）

- **价值**：展示了在超大规模开放课程中提供全天候 AI 助教的可行性，以及用人类助教反馈持续评估和改进 AI 教学行为的做法。
- **可迁移做法**：AI 助教的教学护栏目标是引导而不是直接解答；建立“抽样真实学生提问 → 助教成对比较（单轮/多轮）→ 调整提示词或微调 → 再评估”的持续改进流程；用少量高质量的师生对话示例做少样本提示或微调；模型升级后重新评估。
- **可复制前提**：有课程讲义等资料可用于检索增强；有熟悉课程的助教参与评估。
- **成本优化方向**（论文提出）：按学生提问动态选择更短的系统提示（prompt routing）。
- **给教师的教学设计要点**：
  1. **流程嵌入点**：【出处】duck 同时出现在课程网站、Ed 讨论区和 VS Code 扩展中，提供全天候答疑、代码解释与风格建议。【推论】把 AI 助教放在学生“卡住时最先会去的地方”，同时保留人工助教的答疑时间。
  2. **提示词/护栏设计**：【出处】系统提示词接近 1,000 token 时出现“指令稀释”，AI 仍会给出稍改即可成为完整答案的示例；团队用 50 个精选师生对话示例（其中 7 个多轮）做少样本提示和微调，让 AI 模仿人类助教的引导式提问。【推论】提示词宁短勿长，把“好的引导”用两三段示例对话演示出来，比堆砌规则更有效。
  3. **作业与评价怎么改**：【出处】团队搭建评估平台，由助教对同一提问的两个回答做单轮或多轮成对比较，并用 Elo 评分排序；更换底层模型后重新评估。【推论】把“抽样 → 同行盲评 → 改提示词 → 再评”做成每学期固定的质量流程。
  4. **避坑提醒**：【出处】从 GPT-4 换到 GPT-4o 后，含代码块的消息从 20% 升到 25%；多轮自动评估难以生成逼真的“学生式”提问，人工评审耗时；改进效果以助教偏好为主，没有学生成绩的前后对比。

## 踩坑、局限与反思

- **AI 容易直接给答案**：即使有明确指令，duck 仍频繁给出代码或完整步骤，团队担心学生过度依赖、减少自己写代码和解决问题的机会。
- **模型升级带来意外回退**：更换底层模型可能在不知不觉中改变行为（GPT-4 → GPT-4o 后代码生成增多），需要持续评估。
- **少样本提示的代价**：示例越多，输入越长、成本越高，也会加剧指令稀释。
- **改进并不一致**：个别评估中 V3 显得过于啰嗦、急于给出完整答案；作者提醒单条定性反馈不能推广到整个模型。
- **评估依赖人工**：团队尝试过多轮自动评估，但难以生成足够逼真的“学生式”提问来维持有意义的对话，因此认为由最近当过 CS50 学生的助教来评估最合适；人工评审耗时，难以规模化。
- **证据类型**：改进效果以助教对回答质量的偏好评估为主，论文没有报告学习者成绩的前后对比。

## 原始出处与核查记录

- [Liu, R., Zhao, J., Xu, B., Perez, C., Zhukovets, Y., & Malan, D. J. (2025). Improving AI in CS50: Leveraging Human Feedback for Better Learning. SIGCSE TS 2025（PDF）](https://cs.harvard.edu/malan/publications/fp0627-liu.pdf)
- [Harvard SEAS 新闻：“Quacking” into computer programming](https://seas.harvard.edu/news/quacking-computer-programming)
- [CS50.ai](https://cs50.ai/)
- 核查记录：2026-12-22 对照论文全文核对运行数据、评估设计与局限；v2 升级时逐项复核，链接可访问。
- **关键数字定位**（页码为论文 PDF 页序）：
  - 约 211,000 名学生、1,000 万次提问、每生每年约 1.50 美元、系统提示词近 1,000 token：PDF 第 1 页。
  - 约 210 万条回复（22%）含代码块、约 63.5 万 / 130 万段对话（48%）、GPT-4 → GPT-4o 后 20% → 25% 与 44% → 56%：PDF 第 2 页（2.1.1 Instruction Dilution 与表 1）。
  - “here’s an <example>”约 190 万次、“here’s how you can <verb>”约 21 万次：PDF 第 3 页。
  - 2024 年夏 29 名助教、1,309 次比较、经验丰富助教 58% 偏好 V1：PDF 第 4 页。
  - 2024 年秋 72 名助教（40 名返聘）、480 次比较、约 60% 偏好 V2/V3：PDF 第 5 页；Elo 95% 置信区间：PDF 第 6 页。
- 核查记录（v3 回填）：2026-12-23 重新获取原始出处，逐项定位关键数字，并为教学设计要点标注【出处】/【推论】。
