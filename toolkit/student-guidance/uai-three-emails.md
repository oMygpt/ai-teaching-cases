# 三封“导师式用法”指导邮件

> 来自 [ATC-018](../../cases/higher-ed/018-cl-uai-econometrics-gpt-guidance-rcts.md) · 对应模式 [P01 教会用法，而不只是给工具](../../patterns/P01-teach-usage-not-just-access.md)

## 为什么值得用

【出处】智利阿道夫·伊瓦涅斯大学（UAI）计量经济学课程做了两项随机对照试验：

- 期中前只发“去试试课程 GPT”的鼓励邮件，用的人多了，期中成绩**没有变化**。
- 期末前发下面这三封带可复制提示词的指导邮件，期末成绩提高 **0.21 SD**，及格率提高 **12 个百分点**。

出处：Gallegos, S. (2026). *Guidance Over Adoption: Experimental Evidence on AI-Assisted Learning*. IZA Discussion Paper No. 18513。邮件全文见 PDF 第 30 页附录 D；鼓励邮件对照见第 29 页附录 C。

## 发送时间

| 邮件 | 时间 | 主题 | 用法 |
|---|---|---|---|
| 1 | 期末考前两天，上午 | 把它当导师用 | 诊断提问 + 逐步引导 |
| 2 | 期末考前两天，下午 | 练习题 + 批改 | 出题不给答案，逐题批改 |
| 3 | 期末考前一天，下午 | 学习时核查 AI 的回答 | 让 AI 自查假设、常见错误和合理性 |

## 原文提示词

【原文】以下三段提示词逐字引自论文附录 D（PDF 第 30 页）。论文附录给的是英文版本。版权属于原作者。

**邮件 1：Use it as a tutor**

> "Act as an econometrics tutor for my exam. Do not give me the final answer. Ask me three diagnostic questions (one on binary dependent variables, one on the Gauss–Markov assumptions, and one of your choice), then guide me step by step, asking me to complete the next step myself. At the end, give me a similar exercise to solve on my own and correct it."

**邮件 2：Practice exam questions + correction**

> "Generate five exam-style exercise questions (assumptions, interpretation, Probit, Logit, and linear probability model). Do not provide solutions. I will answer them one by one: correct me and explain any mistakes in two lines. Then give me a similar variation so I can practice again."

**邮件 3：Verify responses when studying**

> "Present and solve an exam-style exercise. Then verify the answer you just gave me: (1) state the necessary assumptions, (2) list two common mistakes a student might make, (3) provide a quick sense check (sign and magnitude), and (4) indicate which part could be incorrect or ambiguous."

【编者翻译】

1. “请你担任我这门考试的计量经济学导师。不要直接给我最终答案。先问我三个诊断性问题（一个关于二元因变量，一个关于高斯–马尔可夫假设，一个由你选），然后一步一步引导我，每一步都让我自己完成下一步。最后出一道类似的题让我独立完成，并帮我批改。”
2. “出五道考试风格的练习题（假设、结果解释、Probit、Logit 和线性概率模型）。不要给答案。我会一道一道作答：请批改，并用两行解释我错在哪里。然后再给我一道类似的变式题，让我再练一次。”
3. “出一道考试风格的题并解答。然后核查你刚才的答案：（1）写出需要满足的假设；（2）列出学生常犯的两个错误；（3）做一个快速的合理性检查（符号和大小）；（4）指出哪一部分可能有错或有歧义。”

## 改成你的课

【编者改编】把方括号里的内容换成你的课程。三封信的结构不变：先当导师，再做练习，最后核查。

**中文模板**

> **第 1 封（考前两天上午）主题：把 AI 当导师用**
> 同学你好：复习时，请打开 [工具链接]，复制下面这段话发给它：
> “请你担任我这门[课程名]考试的导师。不要直接给我最终答案，我中途向你要答案时也不要给，改为给更具体的提示。先问我三个诊断性问题（一个关于[重点 1]，一个关于[重点 2]，一个由你选），然后一步一步引导我，每一步都让我自己完成下一步。最后出一道类似的题让我独立完成，并帮我批改。”
>
> **第 2 封（考前两天下午）主题：练习题 + 批改**
> “出五道考试风格的练习题（[知识点 1]、[知识点 2]……）。不要给答案。我会一道一道作答：请批改，并用两行解释我错在哪里。然后再给我一道类似的变式题。”
>
> **第 3 封（考前一天下午）主题：别全信 AI，核查一下**
> “出一道考试风格的题并解答。然后核查你刚才的答案：（1）写出需要满足的条件或前提；（2）列出学生常犯的两个错误；（3）做一个快速的合理性检查（[本学科的检查方式，如单位、数量级、正负号]）；（4）指出哪一部分可能有错或有歧义。”

**English template**

> **Email 1 (two days before, morning) — Use AI as a tutor**
> "Act as a tutor for my [course] exam. Do not give me the final answer, even if I ask for it later; give a more specific hint instead. Ask me three diagnostic questions (one on [topic 1], one on [topic 2], and one of your choice), then guide me step by step, asking me to complete the next step myself. At the end, give me a similar exercise to solve on my own and correct it."
>
> **Email 2 (two days before, afternoon) — Practice + correction**
> "Generate five exam-style questions on [topics]. Do not provide solutions. I will answer them one by one: correct me and explain any mistakes in two lines. Then give me a similar variation so I can practice again."
>
> **Email 3 (one day before) — Verify the AI**
> "Present and solve an exam-style exercise. Then verify the answer you just gave me: (1) state the assumptions it needs, (2) list two common mistakes a student might make, (3) do a quick sense check ([units / magnitude / sign]), and (4) say which part could be incorrect or ambiguous."

## 注意

- 【出处】原研究的课程 GPT 用课程材料定制过；用通用聊天机器人时，效果可能不同。
- 【出处】原研究是大学计量经济学课程，对象是大学生。
- 【推论】低年级学生可能需要课堂上当场示范，而不只是邮件。
- 【推论】考试前一两天学生动机最强，这个时机可能也是效果的一部分；换成学期初发，效果未知。
