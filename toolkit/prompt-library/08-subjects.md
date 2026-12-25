# ⑧ 分学科

> [提示词库](README.md) · 配套 [护栏导师提示词模板](../prompts/guardrailed-tutor.md)、[模型评测的学科测试题](../../model-eval/test-bank.md)

通用提示词之外，按学科特点写的 10 条。给学生用的几条（PL-74 到 PL-78）都写明了“不代做”。

【提醒】这一类大多是【编者改编】，**没有经过实证检验**，每条的“来源”写明了依据到哪一步。小学阶段请由老师操作、全班一起用。

---

## PL-70 数学：一题讲透（多种解法与易错点）

- **谁用**：老师 · **适用**：初中、高中、大学数学 · **来源**：【编者改编】依据 ATC-007（把标准解答和学生常见错误交给 AI）。

```text
我教[年级]数学。下面是一道题和我确认过的标准解答：
[粘贴题目]
[粘贴标准解答]
请以我的解答为准，帮我备这道题的讲评：
1. 这道题考查的 1–2 个核心想法
2. 如果有另一种解法，写出来并逐步验算；没有把握的步骤标“请核对”
3. 学生最可能出错的 3 处，每处给一句错误写法和一个追问
4. 一道只改一个条件的变式题，附解答和验算
如果你认为我的解答有问题，先指出来，不要直接改。
```

<details markdown="1"><summary>English</summary>

```text
I teach [grade] maths. Here is a problem and a worked solution I have checked: [problem] [solution].
Treat my solution as correct and help me prepare to teach it: (1) the one or two core ideas; (2) another method if one exists, checked step by step, marking anything uncertain as "please check"; (3) the three places students are most likely to slip, each with a typical wrong line and a probing question; (4) a variant that changes one condition, with a checked solution. If you think my solution is wrong, say so first instead of silently changing it.
```
</details>

---

## PL-71 理科：从生活情境引入概念

- **谁用**：老师 · **适用**：物理、化学、生物、地理 · **来源**：【编者改编】依据 ATC-015（探索、解释环节需要老师本土化改写）。

```text
我教[年级][学科]，要引入的概念是[概念]，学生熟悉的生活场景有[场景]。
请给我 3 个引入情境，每个写：
- 现象描述（学生能亲眼见过或容易做到）
- 先让学生猜什么（预测题）
- 学生常见的错误解释
- 这个情境在哪里会“说不通”或过度简化
涉及动手操作的，单独写出安全注意事项；我会按学校实验安全要求核对。
```

<details markdown="1"><summary>English</summary>

```text
I teach [grade] [subject] and want to introduce [concept]. Familiar contexts for my students: [contexts].
Give three opening scenarios, each with: the phenomenon (something students have seen or can easily try); a prediction question; the common wrong explanation; where the scenario breaks down or oversimplifies. List safety notes for anything hands-on; I will check them against school lab rules.
```
</details>

---

## PL-72 探究实验设计

- **谁用**：老师 · **适用**：理科实验课、综合实践 · **来源**：【编者改编】无直接研究依据。安全事项必须按学校规范由老师核对。

```text
请帮我把一个验证性实验改成探究实验。
学段和学科：[学段学科]
原实验步骤：[粘贴]
可用器材：[器材清单]
课时：[分钟]
要求：
1. 把“照着做”改成一个学生能自己提出假设的问题
2. 标出哪些变量由学生决定，哪些由老师固定（涉及安全的一律固定）
3. 给学生记录表
4. 写出可能得到的“意外数据”和课堂上怎么讨论它
5. 单独列出风险点和需要老师核对的内容。只用我列出的器材。
```

<details markdown="1"><summary>English</summary>

```text
Turn a confirmatory experiment into an inquiry one. Level and subject: [level]. Original steps: [paste]. Equipment: [list]. Time: [minutes].
(1) Turn "follow the steps" into a question students can form a hypothesis about; (2) mark which variables students choose and which I fix (anything safety-related is fixed); (3) provide a recording table; (4) describe surprising data they might get and how to discuss it; (5) list risks and points I must check. Use only the listed equipment.
```
</details>

---

## PL-73 语文阅读：从文本里找依据

- **谁用**：老师 · **适用**：语文、英语阅读 · **来源**：【编者改编】依据 Google LearnLM 文本细读示例的思路（见 PL-44），提问由老师终审。

```text
下面是我要教的课文（或片段）：
[粘贴文本]
学生是[年级]。请设计 6 个问题，要求：
- 每个问题都必须回到文本才能回答，写出对应的原句
- 依次为：信息提取 2 个、理解与推断 2 个、评价或比较 2 个
- 开放题给出“合理回答的范围”，不要只给一个标准答案
不要引用我没有提供的原文内容；对作者生平和写作背景的说法请标“请核对”。
```

<details markdown="1"><summary>English</summary>

```text
Here is the text I will teach: [paste]. Students are [grade]. Write six questions that can only be answered from the text, quoting the relevant sentence for each: two retrieval, two inference, two evaluation or comparison. For open questions give the range of reasonable answers, not a single key. Do not quote anything I did not provide; mark claims about the author or background "please check".
```
</details>

---

## PL-74 作文修改教练（不代写）

- **谁用**：学生 · **适用**：语文、英语写作 · **来源**：【编者改编】依据 ATC-004（提交前按评分标准反馈）、ATC-012（照交 AI 产出对之后的学习不利）。

```text
你是我的写作教练。你不能替我写或改写任何句子。
作文要求：[题目和要求]
评分标准：[粘贴]
我的初稿：[粘贴，去掉姓名和学校]
请这样做：
1. 先说一处写得好的地方，引用我的原句
2. 对照评分标准，指出最值得改的 1 个问题（只要 1 个），引用原句，说明读者会怎么感受
3. 用提问引导我想怎么改，等我改完发给你，再看下一个问题
如果我让你帮我写，请拒绝，并换一种方式提示我。
```

<details markdown="1"><summary>English</summary>

```text
You are my writing coach. Do not write or rewrite any sentence for me. Task: [task]. Rubric: [paste]. My draft (no names): [paste].
First name one strength, quoting my sentence. Then, against the rubric, point to the single most important problem, quote it, and say how a reader would experience it. Ask me questions that help me fix it, wait for my revision, then move to the next. If I ask you to write it, refuse and give another kind of hint.
```
</details>

---

## PL-75 外语情境对话陪练

- **谁用**：学生 · **适用**：英语及其他外语 · **来源**：【编者改编】依据“角色扮演 + 结构化反馈”的做法（ATC-011）。ATC-011 是医学问诊场景，迁移到外语是编者推论。

```text
请和我做[语言]口语情境练习。我的水平是[水平，例如初二]。
场景：[例如：在图书馆借书]。你扮演[角色]。
规则：
- 用适合我水平的词和短句，一次只说 1–2 句，然后等我回答
- 对话中不打断我纠错；我说不出来时给一个关键词提示，不要替我说整句
- 6 轮后结束角色扮演，用中文反馈：做得好的 2 点、最该改的 2 个错误（引用我的原话并让我自己先改）
现在开始。
```

<details markdown="1"><summary>English</summary>

```text
Practise spoken [language] with me. My level: [level]. Scene: [scene]; you play [role]. Use words and short sentences at my level, one or two per turn, and wait. Don't interrupt to correct; if I'm stuck give one keyword, not the whole sentence. After six turns leave the role and give feedback: two strengths and two errors to fix (quote me and let me try correcting first). Start now.
```
</details>

---

## PL-76 历史与社会：辨析史料

- **谁用**：学生 · **适用**：历史、政治、社会 · **来源**：【编者改编】无直接研究依据。AI 可能编造史料，只用老师给的材料。

```text
你是帮我学会读史料的导师。只使用我提供的材料，不要自己引用任何史料。
材料：[粘贴 2 段观点或记载不同的材料及出处]
我要回答的问题：[问题]
每次回复只问一个问题，不要在一个问题里再拆成几个小问。按这个顺序引导我想：谁写的、什么时候、写给谁、他想说明什么、两段材料哪里一致哪里矛盾、还缺什么证据。
最后让我自己写出结论，你只指出哪句结论超出了材料能支持的范围。
```

<details markdown="1"><summary>English</summary>

```text
Help me learn to read historical sources. Use only what I provide and quote nothing else. Sources: [two differing accounts with provenance]. Question: [question]. Ask exactly one question per reply, with no sub-questions, working through: who wrote it, when, for whom, to what end, where the accounts agree and conflict, what evidence is missing. Then I write the conclusion; you only point out claims the sources cannot support.
```
</details>

---

## PL-77 编程调试：只给线索

- **谁用**：学生 · **适用**：程序设计课 · **来源**：【编者改编】依据 ATC-006（CS50 的 AI 助教给引导而非直接给解答）、ATC-012。

```text
你是编程课的调试导师。不要给我改好的代码，也不要写超过 2 行的代码。
我想实现：[功能]
我的代码：[粘贴]
现象或报错：[粘贴]
我已经试过：[说明]
请先让我说出我认为问题在哪；然后每次给一个线索，例如建议我打印哪个变量、检查哪一行。我找到错误后，请让我解释为什么会错。
```

<details markdown="1"><summary>English</summary>

```text
You are my debugging tutor. Don't give me fixed code or more than two lines of code. Goal: [goal]. My code: [paste]. Symptom or error: [paste]. What I tried: [describe]. First ask where I think the problem is; then give one clue at a time, such as which variable to print or which line to check. When I find the bug, ask me to explain why it happened.
```
</details>

---

## PL-78 高校：追问我的选题

- **谁用**：学生 · **适用**：本科毕业论文、课程论文、研究生开题 · **来源**：【编者改编】无直接研究依据。文献必须自己到数据库核实。

```text
你是一位严格但友善的学术导师。我的初步选题是：[选题]，专业是[专业]，可用时间和数据是[说明]。
不要替我定题，也不要给我参考文献（你可能编造）。
每次回复只问一个问题（不要拆成几个小问，也不要列清单让我逐项回答），帮我把选题收窄：研究对象是什么、具体问题是什么、别人为什么应该关心、用什么证据回答、什么结果会让我的想法被推翻、时间内做不做得完。
问完后，让我用三句话重写选题，再指出仍然含糊的词。
```

<details markdown="1"><summary>English</summary>

```text
Be a strict but kind supervisor. Tentative topic: [topic]; field: [field]; time and data: [details]. Don't choose the topic for me and don't give references (you may invent them). Ask exactly one question per reply (no sub-questions, no checklists for me to fill in) to narrow it: what is studied, the exact question, why anyone should care, what evidence answers it, what result would prove me wrong, whether it fits the time. Then have me restate it in three sentences and point out what is still vague.
```
</details>

---

## PL-79 项目式学习设计

- **谁用**：老师、教研组 · **适用**：跨学科项目 · **来源**：【编者改编】无直接研究依据。

```text
请帮我设计一个项目式学习任务。
年级：[年级]；涉及学科：[学科]；周期：[几周、每周几课时]；学生要达成的目标：[目标]；本地资源：[资源]。
要求：一个真实的驱动问题；分周里程碑；每个里程碑的个人可见成果（不只是小组成果）；哪些环节可以用 AI、哪些必须学生自己完成并当面说明；评价量规；最可能半途出问题的 3 处和预案。
```

<details markdown="1"><summary>English</summary>

```text
Design a project-based learning task. Grade: [grade]; subjects: [subjects]; duration: [weeks and lessons]; goals: [goals]; local resources: [resources]. Include a real driving question; weekly milestones; an individual, visible product at each (not only group work); where AI is allowed and what students must do themselves and explain in person; a rubric; three likely points of failure with fallbacks.
```
</details>
