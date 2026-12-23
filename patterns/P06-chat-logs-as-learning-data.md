---
id: P06
title: 把 AI 对话记录当作学情数据
title_en: Treat AI chat logs as learning data
summary: 学生与 AI 的对话记录能告诉教师学生卡在哪里、是否在索要答案、到底有没有在用；定期抽看并归类，比问卷更真实。
summary_en: Student–AI chat logs show teachers where students get stuck, whether they are asking for answers, and whether they use the tool at all. Regular sampling and coding is more truthful than a survey.
cases: [ATC-004, ATC-006, ATC-009, ATC-019, ATC-007, ATC-002]
counter_cases: []
evidence_strength: 初步
stage_scope: [K12, 高校, 终身学习]
updated: 2026-12-23
---

# P06 把 AI 对话记录当作学情数据

> English: [P06-chat-logs-as-learning-data.en.md](P06-chat-logs-as-learning-data.en.md)

## 要解决的问题

学生和 AI 的对话是一种过去没有的数据：它记录了学生在什么时候、问了什么、怎么问的。教师能从中看到什么？怎样用才不越界？

## 核心做法

【推论】以下是编者从多个案例归纳的做法：

1. **每周抽看一批对话**（如 20 段），按主题归类学生的卡点，下一节课针对性讲解。
2. **盯住“索要答案”类消息的比例**，它是 AI 被当作答案机的早期信号。
3. **用后台使用数据判断“有没有在用”**，不要只信问卷。
4. **提前告知学生**：谁会看对话、看来做什么、数据怎么保存；尊重学生的隐私顾虑。

## 证据

| 案例 | 设计 | 发现（均来自原始出处） | 证据强度 |
|---|---|---|---|
| [ATC-004](../cases/higher-ed/004-au-sydney-biology-cogniti-agents.md) 悉尼大学生物 | 课程实证报告 | 教师分析对话记录，发现学生集中求助学术写作、考核准备、科学概念应用和证据整合，据此调整教学；部分学生担心数据隐私 | 2 |
| [ATC-006](../cases/lifelong/006-us-cs50-duck-ai-teaching-assistant.md) 哈佛 CS50 | 大规模运行数据 | 分析 1,000 万条消息发现 22% 的回复含代码块、“here’s an example”类直接给做法的说法约出现 190 万次，据此改进提示词 | 2 |
| [ATC-009](../cases/higher-ed/009-cn-tsinghua-maic-multi-agent-classroom.md) 清华 MAIC | 课程实证报告 | 课内聊天消息的数量和长度与测验成绩正相关，控制前序成绩后仍显著 | 2 |
| [ATC-019](../cases/higher-ed/019-th-sut-pharmacology-voluntary-chatbot-quasi-exp.md) 泰国药理学 | 整群准实验 | 后台记录显示 44.4% 的学生零使用，而问卷满意度为 3.95/5 | 3 |
| [ATC-007](../cases/k12/007-tr-high-school-math-gpt-tutor-guardrails-rct.md) 土耳其高中数学 | RCT | 对话分析显示，无护栏组学生最常做的是直接索要答案；有护栏组学生随使用增加，更多地请求帮助或自己尝试 | 5 |
| [ATC-002](../cases/k12/002-sg-northoaks-primary-sls-ai-assistants.md) 新加坡小学 | 定性 | 教师可以在平台上查看学生与学习助手的对话记录 | 0 |

## 适用边界与反例

- 【出处】这些案例证明对话记录“能看出问题”，但没有研究检验“教师看了对话并调整教学”之后学生学得更好。表中证据强度是各案例整体研究的评分，不是这一做法本身的证据强度。
- 【出处】[ATC-004](../cases/higher-ed/004-au-sydney-biology-cogniti-agents.md) 的学生顾虑提醒：对话记录涉及隐私，需要透明的告知与处理。
- 【推论】对未成年学生，查看对话记录应遵守学校和当地的数据保护规定，最好只做汇总分析。

## 可以直接拿走的做法

- [每周对话记录抽检流程](../toolkit/process/chat-log-review-routine.md)
- [AI 助教质量的同行盲评流程](../toolkit/process/ai-ta-review-loop.md)

## 开放问题

- 教师根据对话记录调整教学，能带来多大的学习改进？
- 学生知道对话会被教师看到时，提问方式会不会改变？
