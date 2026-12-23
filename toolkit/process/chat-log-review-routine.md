# 每周对话记录抽查流程

> 来自 [ATC-004](../../cases/higher-ed/004-au-sydney-biology-cogniti-agents.md)、[ATC-006](../../cases/lifelong/006-us-cs50-duck-ai-teaching-assistant.md)、[ATC-007](../../cases/k12/007-tr-high-school-math-gpt-tutor-guardrails-rct.md)、[ATC-019](../../cases/higher-ed/019-th-sut-pharmacology-voluntary-chatbot-quasi-exp.md) · 对应模式 [P06 把 AI 对话记录当作学情数据](../../patterns/P06-chat-logs-as-learning-data.md)

## 原研究里看到了什么

- 【出处】ATC-004（悉尼大学生物课）：教师分析对话记录，发现学生主要在学术写作、考核准备、概念应用和证据整合上求助，并据此调整教学。部分学生担心隐私。
- 【出处】ATC-007：消息分析显示，无护栏组学生最常直接要答案；护栏组学生更多地求助或尝试作答。
- 【出处】ATC-019：日志显示 44.4% 的学生从未使用，问卷满意度却有 3.95/5。
- 【出处】这些案例说明对话记录能暴露问题，但**没有研究检验过“教师看记录后调整教学”能否提高学习效果**。

## 每周 30 分钟

【编者改编】

**开学前**
- 告诉学生：谁会看对话记录、为了什么、存多久、会不会影响成绩。（ATC-004）
- 只做汇总分析，不在课堂上点名展示某位学生的对话。

**每周一次**

| 步骤 | 做什么 | 时间 |
|---|---|---|
| 1. 看使用面 | 本周多少学生用过？谁一次都没用？ | 5 分钟 |
| 2. 抽样 | 随机抽 20 段对话 | — |
| 3. 归类 | 每段标一个类别：概念不懂 / 解题卡住 / 直接要答案 / 作业格式 / 与课程无关 | 15 分钟 |
| 4. 找卡点 | 出现最多的两三个知识点是什么？ | 5 分钟 |
| 5. 回到课堂 | 下节课开头花 5 分钟讲这几个卡点（不提具体学生） | 5 分钟 |

**记一张表，看趋势**

| 周 | 使用人数 / 总人数 | “直接要答案”占比 | 本周卡点 | 下节课怎么处理 |
|---|---|---|---|---|

“直接要答案”占比升高，说明 AI 可能正在被当作答案机（ATC-007），可以检查提示词护栏，或在课上再示范一次导师式用法（见 [三封指导邮件](../student-guidance/uai-three-emails.md)）。

**可以让 AI 帮你归类**（先去掉学生身份信息）：

```text
下面是 20 段学生与课程 AI 助手的对话（已去除身份信息）。
请把每段归入一类：概念不懂 / 解题卡住 / 直接要答案 / 作业格式 / 与课程无关。
然后列出出现最多的三个具体知识点，每个附一句学生原话。
```

## 注意

- 学生是未成年人时，遵守学校和当地的数据保护规定。
- 【推论】学生知道老师会看记录后，提问方式可能改变。这一点还没有研究，见 [开放问题](../../patterns/open-questions.md)。

---

## English version

[Source] Logs revealed what students struggled with (ATC-004), answer-seeking under unguarded AI (ATC-007) and non-use hidden behind high satisfaction (ATC-019). No study has tested whether adjusting teaching from logs improves learning.

[Curator-adapted] Thirty minutes a week:
1. Before term, tell students who reads logs, why, for how long, and whether it affects grades. Use aggregates only.
2. Weekly: check how many students used the tool; sample 20 chats; tag each (concept / stuck on a problem / asking for the answer / format / off-topic); find the top two or three sticking points; spend five minutes on them next lesson without naming students.
3. Track usage, the share of answer-seeking and the sticking points week by week. A rising answer-seeking share is a signal to tighten guardrails or re-teach tutor-style use.
4. Follow local data-protection rules for minors.
