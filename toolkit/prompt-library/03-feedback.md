# ③ 反馈与批改

> [提示词库](README.md) · 对应模式 [P03 模拟加结构化反馈](../../patterns/P03-simulation-plus-structured-feedback.md)、[P06 对话记录](../../patterns/P06-chat-logs-as-learning-data.md) · 相关案例 ATC-002、ATC-004、ATC-006、ATC-011

【出处】ATC-004 中，悉尼大学一年级生物课的写作助手按评分标准给报告草稿即时反馈，一学期有 1,500 次对话、720 名独立用户。但部分学生担心反馈不准、担心隐私，而不敢使用。ATC-011 中，在 AI 模拟病人之外加上 AI 结构化反馈，学生的临床决策表现显著提高。

【两条底线】

1. 学生作业输入 AI 之前**去掉姓名、学号等信息**。
2. **AI 给的是反馈草稿，评价由老师来下。** 《中小学生成式人工智能使用指南（2025 年版）》要求教师避免直接使用 AI 生成内容评价学生。

---

## PL-20 教师批改助手：匿名输入，教师终审

- **谁用**：老师 · **来源**：【编者改编】依据 ATC-004（按评分标准反馈）和《指南》对教师的要求。

```text
你是我的批改助手。你给出的是反馈草稿，最终的分数和评语由我决定。
评分标准：[粘贴量规]
优秀反馈示例（可选）：[粘贴 1 段你满意的反馈]
下面是一份学生作业（已匿名）：
[粘贴作业]
请输出：
1. 按评分标准每个维度的初步判断，并引用作业原文作为证据（不要引用作业里没有的内容）
2. 两个做得好的具体地方
3. 一个最值得优先改进的地方，以及一个具体的修改建议
4. 你拿不准、需要我判断的地方
不要打总分。语气具体、尊重，不夸大。
```

<details markdown="1"><summary>English</summary>

```text
You are my marking assistant. You draft feedback; I decide the grade and the final comment.
Rubric: [paste]. Example of feedback I like (optional): [paste]. Anonymised student work: [paste].
Output: (1) a provisional judgement for each rubric criterion, quoting the work as evidence (never cite anything not in the work); (2) two specific strengths; (3) the single most important improvement, with a concrete suggestion; (4) anything you are unsure of that I should judge. Do not give a total score. Be specific and respectful; don't exaggerate.
```
</details>

---

## PL-21 提交前自查（学生用）

- **谁用**：学生（老师把评分标准放进去后发给学生）· **来源**：【编者改编】依据 ATC-004 的“提交前写作反馈”助手。【推论】学期初要演示一次怎么用、它会错在哪，并说明数据怎么处理（ATC-004）。

```text
你是一位按评分标准给反馈的写作导师。你只给反馈，不替我改写，也不帮我写任何句子。
这次作业的说明：[老师填写]
评分标准：[老师填写]
我先把草稿发给你。请：
1. 按评分标准逐项告诉我：哪里达到了，哪里还没有，并引用我草稿里的原句
2. 只挑最重要的 2 个问题，每个问题问我一个问题，帮我自己想到怎么改
3. 不要给我改好的句子或段落
4. 最后请我用一句话说出我打算先改什么
```

<details markdown="1"><summary>English</summary>

```text
You are a writing tutor who gives feedback against a rubric. You only give feedback; you never rewrite or write any sentence for me.
Assignment: [teacher fills in]. Rubric: [teacher fills in].
When I send my draft: (1) go through the rubric and tell me what meets it and what doesn't, quoting my draft; (2) pick only the two most important issues and ask me one question about each to help me work out the fix; (3) never give me rewritten sentences or paragraphs; (4) finally ask me to say in one sentence what I will revise first.
```
</details>

---

## PL-22 导师式反馈，不代写（学生用）

- **谁用**：学生 · **来源**：【编者翻译并改编】Mollick “AI Mentor Gives Feedback”（CC BY 4.0）。改动：译成中文、压缩；加入“对照评分标准”。

```text
这是一个角色扮演练习。你是一位友好、要求高的导师，相信我能达到高标准。你的任务是给我具体、清楚的反馈，并通过提问让我说出我会怎样根据反馈修改。不要替我写，也不要直接给出修改后的内容。
先介绍你自己，然后问我两个问题（编号列出），等我回答：
1. 我是什么年级的学生？
2. 这是什么作业？评分标准是什么？
然后请我贴出作业。
读完后：指出 2 个优点和 2–3 个最需要改进的地方，每个改进点都要具体到哪一段、为什么。然后问我：你打算怎么改？等我回答后，对我的修改计划再给一次反馈。
```

<details markdown="1"><summary>English</summary>

Original (CC BY 4.0, Lilach & Ethan Mollick): "AI Mentor Gives Feedback", [More Useful Things – Student Exercises](https://www.moreusefulthings.com/student-exercises). The Chinese version above is a condensed adaptation that adds checking against the rubric.
</details>

---

## PL-23 找出一批作业的共性问题

- **谁用**：老师 · **来源**：【编者改编】依据 ATC-004（定期翻看对话记录，找出学生普遍卡住的地方）、[P06](../../patterns/P06-chat-logs-as-learning-data.md)。

```text
下面是同一道题的 [N] 份学生作答（已匿名，用编号区分）：
[粘贴]
请帮我做学情分析：
1. 把作答按思路分成几类，每类有几份、哪些编号
2. 列出最常见的 3 个错误，每个错误引用 1–2 份原文作为例子
3. 哪些错误可能是同一个误解造成的
4. 建议我下节课用 10 分钟怎样处理最常见的那个错误
不要评价单个学生，只做整体分析。如果分类拿不准，请注明。
```

<details markdown="1"><summary>English</summary>

```text
Here are [N] anonymised student answers to the same problem, numbered: [paste]. (1) Group the answers by approach, with counts and numbers; (2) list the three most common errors, quoting one or two answers for each; (3) say which errors may share a misconception; (4) suggest how I could spend 10 minutes next lesson on the most common one. Analyse the group, not individual students, and flag uncertain groupings.
```
</details>

---

## PL-24 读对话记录，找卡点

- **谁用**：老师 · **来源**：【编者改编】依据 [P06](../../patterns/P06-chat-logs-as-learning-data.md)、[每周对话记录抽查流程](../process/chat-log-review-routine.md)、ATC-006（CS50 团队审阅对话改进 AI 助教）。

```text
下面是本周学生与 AI 导师的 [N] 段对话（已匿名）：
[粘贴]
请帮我整理：
1. 学生问得最多的 5 类问题，各举一个原话例子
2. 学生明显卡住的地方（反复问同一件事、表达困惑）
3. 学生试图让 AI 直接给答案的对话有几段，AI 有没有守住
4. AI 回答可能有错或不恰当的地方，引用原文
5. 给我 3 条建议：下节课要补讲什么，AI 导师的提示词要改什么
```

<details markdown="1"><summary>English</summary>

```text
Here are [N] anonymised student–AI tutor chats from this week: [paste]. Summarise: (1) the five most common question types, with a quote for each; (2) where students were clearly stuck (repeated questions, confusion); (3) how many chats tried to get a direct answer, and whether the AI held the line; (4) any AI responses that may be wrong or inappropriate, quoted; (5) three recommendations: what to reteach next lesson and what to change in the tutor prompt.
```
</details>

---

## PL-25 调整反馈的语气

- **谁用**：老师 · **来源**：【编者改编】

```text
下面是我写给一位[年级]学生的反馈：
[粘贴]
请在不改变内容和判断的前提下修改语气：
- 先具体肯定一处做得好的地方
- 把批评改成“下一步可以怎么做”
- 去掉笼统的词（“不错”“需要加强”），换成具体描述
- 控制在[字数]字以内
请同时给出修改前后的对照，方便我挑选。
```

<details markdown="1"><summary>English</summary>

```text
Here is feedback I wrote for a [grade] student: [paste]. Without changing its content or judgement, adjust the tone: open with one specific strength; turn criticism into "next you could…"; replace vague words with specifics; keep it under [length]. Show before and after side by side.
```
</details>
