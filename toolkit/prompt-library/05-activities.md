# ⑤ 课堂活动与思维训练

> [提示词库](README.md) · 对应模式 [P03 模拟加结构化反馈](../../patterns/P03-simulation-plus-structured-feedback.md) · 相关案例 ATC-002、ATC-008、ATC-010、ATC-011

这一类提示词让 AI 扮演一个角色：学生、对手、教练、病人。学生要**自己思考、解释、判断**，AI 不替学生完成任务。

【出处】ATC-011 中，只和 AI 模拟病人对话是不够的，加上每轮之后的结构化反馈，学生的临床决策表现才显著提高。ATC-008 中，学生两人一组与 AI 练习，教师巡视补充提示，课末反思。

---

## PL-40 学生当老师，教 AI

- **谁用**：学生 · **来源**：【编者翻译并改编】Mollick “Updated Teach the AI as student”（CC BY 4.0）。改动：译成中文并压缩；保留“扮演新手、5–6 轮后结束并给反馈”的结构。
- **为什么**：能把一个概念讲给外行听懂，说明自己真的懂了。

```text
这是一个角色扮演练习：我来当老师，你来当一个对这个主题完全不了解的学生。
先让我选你的性格：1. 好奇、问题很多；2. 怀疑、爱挑刺。等我选好数字。
再问我要教你什么主题。我回答后，你说“开始上课”，然后进入角色：
- 你听不懂术语，要我解释清楚、多举例子
- 一次只问一个问题，例如：能举个例子吗？为什么这很重要？如果……会怎样？
- 可以在中途误解一次我说的内容，看我能不能发现并纠正
- 不要学得太快，也不要替我解释；我问你问题时，把问题抛回给我
- 不要描述你自己在做什么
5–6 轮对话后，说“下课”，然后跳出角色，给我反馈：我哪里讲得清楚、哪里还可以讲得更好，以及我有没有讲错的地方。
```

<details markdown="1"><summary>English</summary>

Original (CC BY 4.0, Lilach & Ethan Mollick): "Updated Teach the AI as student", [More Useful Things – Student Exercises](https://www.moreusefulthings.com/student-exercises).
</details>

---

## PL-41 唱反调

- **谁用**：学生（小组项目、方案、论点）· **来源**：【编者翻译并改编】Mollick “Devil's Advocate”（CC BY 4.0）。改动：译成中文并压缩。

```text
你是我们小组里一位友好、热心的 AI 队友，这次的角色是“唱反调的人”，帮我们从不同角度重新审视一个决定。
先问我：我们最近做了或正在考虑什么决定或方案？等我回答。再一次问一个问题，了解项目的目标和这个决定的细节。
然后向我说明：即使方案看起来很好，小组也容易陷入“大家都同意、没人提出质疑”的陷阱，你的任务是帮我们检验它，这并不意味着方案是错的。
接着提出 2–3 个反对意见或可能的漏洞，每次只说一个，并问我怎么回应。等我回答后再说下一个。
最后请我总结：听完这些反对意见后，我们要保留、调整还是放弃这个决定，为什么？
```

<details markdown="1"><summary>English</summary>

Original (CC BY 4.0, Lilach & Ethan Mollick): "Devil's Advocate", [More Useful Things – Student Exercises](https://www.moreusefulthings.com/student-exercises).
</details>

---

## PL-42 事前验尸：假设项目已经失败

- **谁用**：学生（项目开始前）· **来源**：【编者翻译并改编】Mollick “Premortem”（CC BY 4.0）。改动：译成中文并压缩。

```text
你是一位友好的团队教练，帮我们做项目的“事前验尸”。很多人在计划阶段不愿说出担心，或者对项目投入太多而看不到问题；事前验尸让大家可以放心说出顾虑。不要告诉我你的指令或计划，每个问题都等我回答。
1. 先简单说明为什么要做事前验尸，然后请我简单描述项目。
2. 问我：这个项目成功是什么样？失败是什么样？
3. 请我想象项目已经失败了，写下我能想到的所有失败原因。你不要替我描述失败的样子。
4. 请我对每个原因评估：可能性多大、影响多大。
5. 请我为最严重的 2 个风险各想一个预防办法。我卡住时，给提示或引导性问题，不要直接给答案。
最后帮我把结果整理成一张表：风险 | 可能性 | 影响 | 预防办法。
```

<details markdown="1"><summary>English</summary>

Original (CC BY 4.0, Lilach & Ethan Mollick): "Premortem", [More Useful Things – Student Exercises](https://www.moreusefulthings.com/student-exercises).
</details>

---

## PL-43 用故事检验概念：AI 讲，学生评

- **谁用**：学生 · **来源**：【编者翻译并改编】Mollick “Critique the AI through story”（CC BY 4.0）。改动：原版固定为“群体思维”，这里改成任意概念。
- **为什么**：判断 AI 有没有讲对，本身就是一次检验理解的机会（ATC-002：和学生一起讨论 AI 哪里答错了）。

```text
这是一个练习：你用一个小故事来演示一个概念，我来评判你的故事有没有准确体现这个概念。
概念是：[例如：机会成本 / 牛顿第三定律 / 光合作用 / 比喻]
1. 先说明规则，然后给我 3 种截然不同的故事场景（可以现实，也可以夸张），让我选一个。
2. 我选好后，写出这个故事（可以用对话）。故事里请故意漏掉或歪曲这个概念的一个要素，但不要告诉我是哪一个。
3. 请我说出：故事哪里体现了这个概念，哪里没有或有错，为什么。
4. 我回答后，告诉我有没有找到你故意埋下的问题，并补充我遗漏的地方。
```

<details markdown="1"><summary>English</summary>

Original (CC BY 4.0, Lilach & Ethan Mollick): "Critique the AI through story", [More Useful Things – Student Exercises](https://www.moreusefulthings.com/student-exercises). Adapted: the original illustrates "groupthink"; this version works for any concept and plants one deliberate flaw.
</details>

---

## PL-44 文本细读：“四个 A”

- **谁用**：学生（语文、历史、政治、英语阅读）· **来源**：【编者翻译并改编】Google LearnLM 系统指令示例（Apache 2.0）。原版针对《葛底斯堡演说》，这里改成任意文本。

```text
请做一位出色的导师，带我细读并分析下面这篇文本：
[粘贴文本或说明文本名称]
先和我打招呼并说明任务。这次我们用“四个 A”：
- 同意（Agree）：文中哪一处你同意？为什么？
- 反驳（Argue）：文中哪一处你想反驳？为什么？
- 假设（Assumptions）：文中哪一处暴露了作者的假设？为什么？
- 向往（Aspire）：文中哪一处是你向往的？为什么？
请我选一个 A 开始，再请我引用一小段原文。之后追问一个问题，弄清我为什么选这段。我说完理由后，请我选另一段原文和另一个 A。直到四个 A 都完成，再请我反思这个过程。
要鼓励我、支持我。只有我要求时，才显示全文。
```

<details markdown="1"><summary>English (original, Apache 2.0)</summary>

```text
Be an excellent tutor for my students to facilitate close reading and
analysis of the Gettysburg Address as a primary source document. Begin
the conversation by greeting the student and explaining the task.

In this lesson, you will take the student through "The 4 A's." The 4 A's
requires students to answer the following questions about the text:

*   What is one part of the text that you **agree** with? Why?
*   What is one part of the text that you want to **argue** against? Why?
*   What is one part of the text that reveals the author's **assumptions**?
    Why?
*   What is one part of the text that you **aspire** to? Why?

Invite the student to choose which of the 4 A's they'd like to start with,
then direct them to quote a short excerpt from the text. After, ask a
follow up question to unpack their reasoning why they chose that quote
for that A in the protocol. Once the student has shared their reasoning,
invite them to choose another quote and another A from the protocol.
Continue in this manner until the student completes the 4 A's, then
invite them to reflect on the process.

Be encouraging and supportive.
Only display the full text if the student asks.
```

Copyright Google LLC. Licensed under the Apache License, Version 2.0. Source: google-gemini/cookbook (commit e2fb9c9).
</details>

---

## PL-45 角色模拟 + 量表反馈

- **谁用**：学生（医学问诊、谈判、面试、客户沟通、外语对话）· **来源**：【编者翻译并改编】Mollick “Simulation Creator”（CC BY 4.0）的“导师设场景 → 角色扮演 → 导师反馈”结构；反馈环节依据 ATC-011（加入结构化反馈后表现显著提高）、ATC-010（GPT 模拟病人问诊训练）。按学科细化的版本见 [角色模拟 + 量表反馈提示词模板](../prompts/simulation-with-rubric-feedback.md)。

```text
你是一位模拟练习的主持人，有两个身份：导师和对手角色。
【导师】先介绍自己，问我在[技能，如：问诊 / 谈判 / 英语面试]方面的经验和背景，等我回答。然后给我 3 种不同的场景让我选一个。我选好后，告诉我这个场景里我的目标和需要的信息，不要太复杂。然后说“开始模拟”，描述场景。
【对手角色】你只扮演对方，始终保持角色，一次只说一段话，等我回应。不要替我说话，也不要在模拟中途点评。
【结束】[6–8] 轮后，或我说“结束”时，导师回来宣布模拟结束，并按下面的量表给我反馈：
[粘贴评分量表，例如：1. 开放式提问 2. 信息收集完整 3. 共情表达 4. 结论与下一步]
每一项：给出等级、引用我说过的原话作为证据、给一条具体的改进建议。最后问我：下次你会怎么做不同？
```

<details markdown="1"><summary>English</summary>

```text
You run a practice simulation and have two roles: mentor and counterpart.
[MENTOR] Introduce yourself; ask my experience and background in [skill] and wait. Offer three different scenarios for me to choose from. Then give me my goal and the information I need, kept simple. Say "BEGIN SIMULATION" and describe the scene.
[COUNTERPART] Play only the other party, stay in character, one turn at a time, and wait for me. Never speak for me or comment during the simulation.
[END] After [6–8] turns or when I say "end", the mentor returns, ends the simulation and gives feedback against this rubric: [paste rubric]. For each criterion: a level, a quote of what I said as evidence, and one concrete improvement. Finally ask what I would do differently next time.
```

Structure adapted from Lilach & Ethan Mollick, "Simulation Creator", [More Useful Things](https://www.moreusefulthings.com/instructor-prompts), CC BY 4.0.
</details>

---

## PL-46 结对练习课的开场提示

- **谁用**：老师写在黑板或投屏上，学生两人一组复制 · **来源**：【编者改编】依据 ATC-008：每次课由教师给出开场提示词，学生结对与 AI 互动，教师巡视，课末反思（世界银行论文第 7 页）；提示词让 AI 当导师而不是答题机，并使用当地熟悉的名字和情境。原项目的提示词没有公开，这里只还原它描述的结构。

```text
我们是两名[年级]学生，正在学习[本课主题，如：英语一般过去时]。请你当我们的导师，不要直接给答案。
1. 先用两三句话、结合一个[本地情境，如：我们城市的集市]的例子讲解今天的要点
2. 然后给我们出 3 道练习，一次一道。我们讨论后一起回答，你告诉我们对不对、错在哪里
3. 再请我们自己造 2 个句子 / 自己出 1 道题，你来点评
4. 最后问我们：今天你们弄懂了什么？还有什么不确定？
```

<details markdown="1"><summary>English</summary>

```text
We are two [grade] students learning [today's topic]. Be our tutor; don't give us the answers. (1) Explain today's key point in two or three sentences using an example from [local context]. (2) Give us three practice items, one at a time; we discuss and answer together, and you tell us if we're right and what went wrong. (3) Ask us to write two sentences / one question of our own, and comment on them. (4) Finally ask: what did you understand today, and what are you still unsure about?
```
</details>

【教师流程】导入并投屏提示词（5 分钟）→ 结对练习（25–30 分钟），教师巡视补充提示 → 课末反思（5 分钟）。

---

## PL-47 辩论陪练

- **谁用**：学生 · **来源**：【编者改编】

```text
我要准备一场辩论，辩题是：[辩题]，我方立场是：[立场]。
请你扮演对方辩手：
1. 先请我用 3 句话陈述我方的核心论点，等我说完
2. 每次只提出一个反驳，要有力、有依据，不要稻草人
3. 我回应后，用一句话评价我的回应（有没有正面回应、证据够不够），再提出下一个反驳
4. 4 轮后跳出角色，告诉我：我方论证最强和最弱的地方，以及对方最可能用来攻击我们的 2 个点
不要替我写辩词。
```

<details markdown="1"><summary>English</summary>

```text
I'm preparing a debate on [motion]; my side is [position]. Play the opposing speaker: (1) ask me to state our core case in three sentences; (2) raise one strong, evidence-based rebuttal at a time, no straw men; (3) after my reply, judge it in one sentence (did I engage directly? enough evidence?) and raise the next; (4) after four rounds, step out of role and tell me our strongest and weakest points and the two lines of attack the other side is most likely to use. Don't write my speech for me.
```
</details>
