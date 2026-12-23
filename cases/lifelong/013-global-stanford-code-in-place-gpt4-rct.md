---
id: ATC-013
title: 斯坦福 Code in Place 全球免费编程课的 GPT-4 随机对照试验：提供 GPT-4 聊天降低了整体课程参与，但使用者的考试成绩估计有所提高
title_en: "The GPT Surprise: Offering Large Language Model Chat in a Massive Coding Class Reduced Engagement but Increased Adopters' Exam Performances (Nie et al., arXiv:2407.09975)"
stage: 终身学习
perspective: 学
ai_role: 个性化练习与自学伴侣
deployment_mode: 机构自建或定制系统
evidence_level: 随机对照试验（RCT）
subject: 编程入门（Python）
country_region: 跨国（146 个国家）
location: 线上·斯坦福大学 Code in Place 免费在线编程课·学习者来自 146 个国家
time_window: 2023 年；课程 2023-04-24 开始，5 月 8 日随机分组，GPT-4 在第 4 周开始提供，5 月 24–26 日进行可选的诊断性考试；论文 v2 发布于 2025-07-15
participants: 免费在线编程课的成年学习者（实验组与对照组平均年龄均为 31.4 岁）；斯坦福大学计算机科学系与教育学院研究团队（Allen Nie、Chris Piech 等）
scale_coverage: 获准注册 8,762 名学生；第 1 周后仍活跃的 5,831 名进入实验，其中处理组 3,581 名（60%）、对照组 2,250 名（40%）；处理组中 510 名（14.2%）在期中考试前使用了 GPT-4；来自 146 个国家
language: 英语
source_language: 英语
institution_or_role: 斯坦福大学 Code in Place 课程与研究团队
tools_models:
  - GPT-4（通过课程内定制的类 ChatGPT 聊天界面提供）
stage_of_activity:
  - 编程概念答疑
  - 自主编程练习
  - 可选诊断性考试
  - 课程参与度分析
reusability: 中
subject_area: 计算机与编程
model_era: GPT-4 级模型（2023–2024）
evidence_detail:
  sample_n: 5831
  sample_unit: 学习者
  duration: 课程第 4 周起提供，至 2023 年 5 月 24–26 日诊断性考试
  implementer: 研究者兼任课教师
  outcome_types:
    - 客观学业成绩
    - 行为与使用数据
  tested_without_ai: 出处未披露
  independent_evaluation: 否
practicality:
  cost_access: 需机构平台或定制开发
  resource_level: 中
  class_size: 大规模开放课程
  teacher_prep: 中
unesco_cft:
  - 4.2 AI–pedagogy integration
  - 2.2 Safe and responsible use
followup:
  status: 未回访
  last_checked: null
  note: ""
verified_date: 2026-12-23
source_urls:
  - https://arxiv.org/abs/2407.09975
tags:
  - 大规模开放课程
  - 终身学习
  - 随机对照试验
  - 参与度下降
  - 跨国
  - 采纳率
status: 已更新
notion_page_id: "43e58c9276f781358921ca4f655751ab"
---

# 斯坦福 Code in Place 全球免费编程课的 GPT-4 随机对照试验：提供 GPT-4 聊天降低了整体课程参与，但使用者的考试成绩估计有所提高

## 教师速读卡

- **做了什么**：斯坦福免费在线编程课 Code in Place 把 5,831 名活跃学习者（来自 146 个国家）随机分组，从第 4 周起给六成学生开放课程内的 GPT-4 聊天界面，提示词里预先放入作业内容以防直接给答案。
- **效果如何**：只有 14.2% 的学生真正用了；开放 GPT-4 反而让参加诊断考试的比例下降 4.3 个百分点，作业和小班课出勤也下降；不过低 HDI 国家学生参考率上升 14.8 个百分点，作者估计使用者考试成绩提高 6.8 个百分点。
- **我可以怎么试**：【推论】开放 AI 时把入口放在学生做题的地方，讲清“什么时候该用”；同时盯住完成率和出勤，按学习者群体分开看影响。
- **需要准备**：嵌入课程的聊天界面或课程专用助手、一份简短的使用说明、按群体拆分的参与数据。
- **最大的坑**：“提供 AI”本身可能降低整体参与，而且对不同国家、不同年龄的学习者影响方向不同。

## Teacher Quick Card

- **What they did**: Stanford's free online programming course Code in Place randomised 5,831 active learners from 146 countries. From week 4, 60% got an in-course GPT-4 chat interface whose prompt included the assignment content to discourage giving away answers.
- **What happened**: Only 14.2% actually used it. Offering GPT-4 cut participation in the diagnostic exam by 4.3 percentage points, with similar drops in assignment completion and section attendance. Exam participation among learners from lower-HDI countries rose 14.8 points, and the authors estimate a 6.8-point exam gain for those who used it.
- **Try it yourself** [Inference]: When you introduce AI, put the entry point where students do the work and explain when to use it. Track completion and attendance alongside scores, broken down by learner group.
- **What you need**: A chat interface embedded in the course or a course-specific assistant, a short usage guide, and participation data you can split by group.
- **Biggest pitfall**: Simply offering AI can lower overall engagement, and the effect can go in opposite directions for learners in different countries and age groups.

## 基本档案（时间、地点、人员与覆盖面）

- **时间**：2023 年。课程于 2023 年 4 月 24 日开始；5 月 8 日（第 4 周开始）随机分组并向处理组发送邮件；9 天后（第 5 周结束）邀请所有学生参加可选的 4 小时期中考试，考试在 5 月 24–26 日进行。论文第二版发布于 2025 年 7 月 15 日。
- **地点**：线上，斯坦福大学 Code in Place 免费在线编程课。
- **人员**：编程初学者，实验组与对照组平均年龄均为 31.4 岁；斯坦福大学研究团队。
- **覆盖面**：获准注册 8,762 名学生；第 1 周完成全部作业、被判定为活跃的 5,831 名学生进入随机对照试验，来自 146 个国家。

## 教学背景与核心痛点

- 大语言模型可以通过聊天界面直接支持学生，但也有人担心学生把它们当作替代自己学习的工具。
- 通用大语言模型已被学生广泛用于学习，但它们对学习的影响研究很少。
- 编程教育是一个有意思的测试场景：大语言模型在编程上表现较强，而基于大语言模型的编程辅助工具正在成为专业软件工程师工作流程的一部分。

## 教学与技术设计（如何设计）

- **随机分组**：5,831 名活跃学生中，60%（3,581 名）随机分到处理组，40%（2,250 名）分到对照组。处理组比例略高，是因为预期处理组可测量的教育结果方差较大。
- **开放时间**：没有在课程一开始就提供 ChatGPT，因为有研究表明过早提供过多提示可能损害学习。
- **界面**：处理组学生在课程内获得定制的类 ChatGPT 界面，使用 GPT-4；首页侧边栏出现 ChatGPT 按钮，并通过邮件告知。界面刻意模仿 ChatGPT 的用户界面，但用不同配色提示学生处于不同的环境。
- **护栏**：研究团队设计提示词，防止学生从 GPT-4 获取直接解答；预先把作业内容加入提示，使 GPT-4 不容易直接给出答案。作者承认没有花足够时间测试这些防护是否容易被绕过。
- **知情说明**：学生使用聊天功能前，会看到一份简要说明，介绍大语言模型的优点和缺点；说明分为偏正面和偏谨慎两个版本。
- **提问引导**：处理组学生被随机分到四组，界面分别展示“编程”“资源”“情感支持”三类建议问题，或完全不展示建议问题。
- **结果指标**：课程参与度（是否参加可选诊断性考试，并以作业完成和小班课出勤验证）以及考试成绩。

## 实际使用方式（如何用 AI）

- 处理组学生可以自愿使用课程内的 GPT-4 聊天界面；只有 **14.2%**（510 名）的处理组学生在期中考试前使用了 GPT-4。
- 学生与 GPT-4 的对话大多围绕编程概念澄清（各条件下 37.6%–53.3%）以及语言和工具支持（13.6%–20.5%）；多数讨论没有偏离主题。
- 试图诱导 GPT-4 给出作业正确答案的对话只占 1–4%；检查记录后没有发现学生通过该界面询问诊断性考试题目，但无法核实学生是否在课外使用了 OpenAI 公开的 ChatGPT。
- 展示不同类型的示例问题会改变学生的对话内容，同一话题在不同组之间的比例差异最高可达 15.7%。

## 实证效果与关键数据（达到了什么效果）

- **采纳率低**：在获得访问权限并收到邮件通知的学生中，只有 14.2% 选择使用课程 GPT 界面。
- **参与度下降**：提供并宣传 GPT-4 使处理组参加可选诊断性考试的比例显著下降 **4.3 个百分点**；作业参与和小班课出勤也出现类似下降。
- **国家差异**：来自人类发展指数（HDI）较低国家的学生获得大语言模型访问权限后，参加考试的比例平均**上升 14.8 个百分点**。
- **使用者的学习效果**：由于采纳率低且考试可选，作者使用因果推断估计方法，估计采用 GPT-4 的学生考试成绩比不使用时平均提高 **6.8 个百分点**。
- **考试参与**：由于考试不是获得课程证书的必要条件，45.8% 的学生参加了考试。
- 说明的正面版与谨慎版之间，长期参与度没有显著差异。

## 意义、价值与可迁移性（意义和价值）

- **价值**：在跨国大规模开放课程中，提供通用大语言模型聊天可能带来复杂的结果：对实际使用者可能有学习收益，但整体参与度下降，而且影响因学习者所在国家而异。
- **作者的判断**：大语言模型在编程入门课中可能有潜在益处，但也可能损害参与度，因此长期影响尚不清楚；需要注意不要降低学生投入课程的意愿。
- **设计启示**：小的引导（如展示不同类型的示例问题）可能影响学生与大语言模型的互动方式。
- **适用边界**：特定课程、特定学生群体、特定时间点；课程为自愿性质，考试为可选。
- **给教师的教学设计要点**：
  1. **流程嵌入点**：【出处】GPT-4 没有在课程一开始就提供，而是从第 4 周开放，理由是过早提供过多提示可能损害学习；入口放在课程首页侧边栏并通过邮件告知，而不是嵌入编程环境，作者认为这种用户体验设计可能影响了结果。【推论】把 AI 入口放在学生实际做题的地方，并在开放时说明什么时候该用、什么时候别用。
  2. **提示词/护栏设计**：【出处】研究团队在提示词中预先加入作业内容，防止 GPT-4 直接给出解答，但承认没有充分测试防护是否容易被绕过；界面随机展示“编程”“资源”“情感支持”三类建议问题或不展示，作者认为这类小引导可能影响学生与模型的互动方式。【推论】上线前请几名学生专门尝试“套答案”，检验护栏是否有效。
  3. **作业与评价怎么改**：【出处】研究把参与度（是否参加可选诊断考试，并以作业完成和小班课出勤验证）作为与成绩并列的主要结果；提供 GPT-4 使考试参与率显著下降 4.3 个百分点。【推论】引入 AI 后，同时追踪完成率和出勤，不只看使用者的成绩。
  4. **避坑提醒**：【出处】获得访问权限的学生中只有 14.2% 使用；整体参与下降，但来自低 HDI 国家的学生参加考试的比例上升 14.8 个百分点；作者提出的“就业威胁”“AI 不信任”等解释只是讨论性假设。【推论】面对多元学习者时分群观察影响，不要只看平均数。

## 踩坑、局限与反思

- **意外的参与度下降**：教育研究中常见的新奇效应在提供大语言模型聊天界面时似乎没有出现。
- **作者提出的解释假设**：包括“就业威胁”假设——获得 GPT 可能让学习者感到编程就业前景受到威胁，参与度下降最大的群体是求职年龄（22–40 岁）和中等经验的编程者；以及“AI 不信任”等假设。这些是作者的讨论性解释，并非已证实的机制。
- **用户体验设计可能影响结果**：通过邮件和首页入口宣传，而不是嵌入编程环境；使用前的说明本身也可能形成摩擦。
- **护栏未充分测试**：没有充分测试防护是否容易被绕过。
- **研究局限**：只涉及计算机科学领域、特定学生群体和特定时间；应谨慎外推到其他情境。

## 原始出处与核查记录

- [arXiv: The GPT Surprise: Offering Large Language Model Chat in a Massive Coding Class Reduced Engagement but Increased Adopters' Exam Performances](https://arxiv.org/abs/2407.09975)
- 文献：Nie, A. et al. (2025). arXiv:2407.09975v2.
- 核查记录：2026-12-22 下载论文全文，核对时间线、样本、界面与护栏设计、结果与局限；链接可访问。
- **关键数字定位**（页码为 arXiv 论文 v2 PDF 页序）：
  - 获准注册 8,762 名、活跃 5,831 名：PDF 第 4 页；146 个国家：PDF 第 2 页；平均年龄 31.4 岁：PDF 第 5 页。
  - 采纳率 14.2%：PDF 第 2、4 页；考试参与下降 4.3 个百分点：PDF 第 2、6 页。
  - 低 HDI 国家参考率上升 14.8 个百分点、使用者成绩估计提高 6.8 个百分点：PDF 第 3 页（详见第 8–9 页）。
  - 45.8% 参加考试：PDF 第 4 页。
- 核查记录（v3 回填）：2026-12-23 重新获取原始出处，逐项定位关键数字，并为教学设计要点标注【出处】/【推论】。
