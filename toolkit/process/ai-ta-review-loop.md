# AI 助教同行盲评改进循环

> 来自 [ATC-006](../../cases/lifelong/006-us-cs50-duck-ai-teaching-assistant.md) · 对应模式 [P02](../../patterns/P02-guardrailed-tutor-hints-not-answers.md)、[P06](../../patterns/P06-chat-logs-as-learning-data.md)

## 原研究里怎么做

【出处】哈佛 CS50 团队为 AI 助教 CS50 Duck 搭了评估平台：

- 助教对同一个学生提问的两个 AI 回答做成对比较（单轮或多轮），用 Elo 评分排序不同版本。
- 累计约 1,000 万次提问；分析发现，尽管提示词要求不给代码，仍有约 22% 的回复（约 210 万条）含代码块。
- 团队精选 50 段师生对话示例（其中 7 段多轮），用于少样本提示和微调。助教更偏好这些版本。
- 换底层模型（GPT-4 → GPT-4o）后重新评估：含代码块的回复从 20% 升到 25%。

出处：Liu et al. (2025), "Improving AI in CS50: Leveraging Human Feedback for Better Learning", SIGCSE TS 2025。

【出处】局限：改进效果以助教偏好衡量，没有学生成绩的前后对比；人工评审耗时；自动生成逼真的“学生式”多轮提问很难。

## 小团队版本

【编者改编】不需要搭平台，用一张表格就能做。适合一个课程组或教研组，每学期做一两次。

**1. 抽样（30 分钟）**
从真实对话中抽 20 条学生提问，去掉学生姓名等身份信息。

**2. 生成两个版本（30 分钟）**
把同样的 20 个问题分别发给“当前提示词”和“修改后的提示词”，各得一个回答。

**3. 盲评（每人 30 分钟）**
把两个回答随机标成 A、B，表格里不写哪个是新版本。两三位老师各自判断：

| 问题 | A 还是 B 更好？ | 是否给出了答案或可直接照抄的内容？ | 是否有错误？ | 一句理由 |
|---|---|---|---|---|

**4. 汇总（20 分钟）**
统计新版本赢了几次、“给答案”的比例、错误数。新版本明显更好才替换。

**5. 留存好例子**
把评审中“最像好老师”的几段回答存下来，放进提示词当示例对话。【出处】CS50 用精选示例对话代替冗长规则后效果更好。

**6. 换模型时再来一次**

## English version

[Source] CS50 built a platform where TAs compared two AI replies to the same student question and ranked versions with Elo ratings. Despite instructions, 22% of replies contained code blocks; 50 curated example dialogues used for few-shot prompting and fine-tuning were preferred by TAs; switching from GPT-4 to GPT-4o raised code-block replies from 20% to 25%. Improvement was measured by TA preference, not student outcomes.

[Curator-adapted] A spreadsheet version for a small team, once or twice a term:
1. Sample 20 real, de-identified student questions.
2. Run them through the current and the revised prompt.
3. Label replies A/B at random. Two or three teachers judge which is better, whether it gives the answer away, whether it has errors, with one line of reasoning.
4. Count wins, give-away rate and errors. Switch only if the new version is clearly better.
5. Save the best replies as example dialogues for the prompt.
6. Repeat whenever the model changes.
