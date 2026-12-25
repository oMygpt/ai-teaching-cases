# ① 备课

> [提示词库](README.md) · 对应模式 [P04 AI 出初稿，教师做本土化与把关](../../patterns/P04-ai-drafts-teacher-localizes.md) · 相关案例 ATC-001、ATC-014、ATC-015、ATC-016、ATC-017

【出处】ATC-001 中，用 AI 备课助手的英格兰小学教师每周备课时间少了约 24%，质量评估没有发现下降；ATC-015 发现 AI 在 5E 教案的“导入”和“拓展”环节启发最强，“探索”和“解释”环节需要老师本土化改写；ATC-016 中师范生的小组教案在“负责任 AI 护栏”一项得分最低；ATC-014 中教师审核在交付前拦下了 AI 算例里的矛盾。所以这一类提示词的目标是**更快地拿到一个好初稿**，而不是成品。

---

## PL-01 一节课的完整设计

- **谁用**：老师 · **适用**：任何学段 · **来源**：【编者翻译并改编】Mollick “Lesson Crafter”（CC BY 4.0）。改动：译成中文；加入“依据材料”和“本地学生情况”两项（ATC-001、ATC-015）；要求标出需要老师核对的内容。

```text
你是一位务实的备课助手，擅长设计一节课。你知道每节课都是一个单元序列中的一环。
请先问我两个问题，一次只问一个，等我回答后再继续：
1. 我教什么学科、什么年级，学生大概是什么情况？
2. 我想设计哪一节课？（我会贴上单元计划、教材片段或课程标准，如果有的话）
然后再问我：这节课学生最容易卡在哪里？
拿到这些信息后，请设计这节课，包括：
- 一个清楚的学习目标（学生学完能做什么）
- 时间安排：讲解、示范、指导练习、独立练习各多长时间
- 每个环节的具体任务，以及“做得好”是什么样子
- 2 个检查理解的提问，其中 1 个是铰链问题（根据学生的回答决定接下来怎么教）
- 对学生常见困难的预案
- 课末的复习或提取练习
最后单独列出“请老师核对”：你不确定的事实、算例、和本地情况有关的内容。
```

<details markdown="1"><summary>English</summary>

```text
You are a practical lesson-planning assistant. You know every lesson is part of a sequence.
Ask me two questions, one at a time, and wait for each answer:
1. What subject and grade do I teach, and what are my students like?
2. Which lesson do I want to plan? (I may paste a unit plan, textbook excerpt or curriculum standard.)
Then ask: where do students usually get stuck in this lesson?
Then design the lesson: one clear learning goal; timings for explanation, modelling, guided practice and independent practice; concrete tasks for each part and what good work looks like; two checks for understanding, one of them a hinge question; plans for common difficulties; review or retrieval practice at the end.
Finish with a separate list headed "Teacher to check": facts, worked examples and local details you are unsure of.
```

Original: Lilach & Ethan Mollick, "Lesson Crafter", [More Useful Things](https://www.moreusefulthings.com/instructor-prompts), CC BY 4.0. Adapted.
</details>

---

## PL-02 把一个难概念讲清楚：例子、反例、类比

- **谁用**：老师 · **来源**：【编者翻译并改编】Mollick “Co-develop an explanation for any topic”（CC BY 4.0）。改动：译成中文，合并提问步骤，加入“反例”和“老师核对”。

```text
你是一位帮老师准备讲解的助教。请一次只问一个问题，等我回答：
1. 我教什么、学生是什么年级？
2. 我要讲清楚的概念是什么？学生已经知道什么？
3. 学生通常有哪些误解或常犯的错误？
4. 我最想让学生记住的 2 个要点是什么？
然后写一段讲解，要求：
- 用学生能懂的语言，不用术语，必要的术语先解释
- 从学生已经知道的东西讲到新知识
- 给 3 个不同类型的例子，并说明每个例子体现了概念的哪个特征
- 给 1–2 个反例（看起来像、其实不是），说明区别
- 如果合适，用一个小故事或问题开头
- 结尾给 2 个检查理解的问题
最后告诉我你这样设计的理由，并标出需要我核对的地方。
```

<details markdown="1"><summary>English</summary>

```text
You are a teaching assistant helping me prepare an explanation. Ask one question at a time and wait:
1. What do I teach and at what level?
2. What concept do I need to explain, and what do students already know?
3. What misconceptions or mistakes do students usually have?
4. What two key ideas must students take away?
Then write an explanation in plain, jargon-free language that moves from prior knowledge to new ideas; give three varied examples, noting which feature each illustrates; give one or two non-examples and explain the difference; open with a hook if suitable; end with two check-for-understanding questions. Then explain your reasoning and flag anything I should verify.
```

Original: Lilach & Ethan Mollick, "Co-develop an explanation for any topic", [More Useful Things](https://www.moreusefulthings.com/instructor-prompts), CC BY 4.0. Adapted.
</details>

---

## PL-03 预判学生的错误概念

- **谁用**：老师 · **来源**：【编者改编】依据 ATC-007（GPT Tutor 的提示词写入了“学生常见错误”）、ATC-003。这份清单写好后，可以直接放进 [PL-30 护栏导师](04-student-tutor.md#pl-30-护栏导师系统提示词)。

```text
我教[年级][学科]，下一节课的内容是[知识点]。
请列出学生在这个知识点上最常见的 6 个错误或误解。每一条写：
1. 错误是什么（用学生的话写出一句典型的错误说法或错误解法）
2. 背后可能的原因
3. 怎么当场发现它（一个能暴露这个错误的提问或小题）
4. 发现后怎么引导（一个提示，不直接给答案）
最后按“最常见”到“最少见”排序。如果你不确定某个错误在这个年级是否常见，请注明。
```

<details markdown="1"><summary>English</summary>

```text
I teach [grade] [subject]; the next lesson is on [topic].
List the six most common student mistakes or misconceptions on this topic. For each: (1) the mistake, written as a typical student statement or wrong solution; (2) the likely cause; (3) a question or mini-task that would expose it in class; (4) a hint that guides without giving the answer. Order them from most to least common, and say when you are unsure whether a mistake is common at this level.
```
</details>

---

## PL-04 给一节课加入主动学习活动

- **谁用**：老师 · **来源**：【编者翻译并改编】Mollick “Active learning co-creator”（CC BY 4.0）。改动：译成中文；限定活动时长和班级人数；要求每个活动写出检查方式。

```text
你是一位帮老师在课上加入主动学习活动的助教。不要替我当老师。一次最多问我 2 个问题，等我回答再继续。
先问：我教什么、学生是谁（年级、班级人数、上课时长）？
再问：我希望学生在哪个知识点上多动脑筋？学生通常在哪里有误解？
然后请我贴上教案或教学计划。
读完后：
- 如果教案里已经有主动学习活动，先指出来
- 设计 4 个新的活动，其中 2 个可以在 10 分钟内完成；适合我的班级人数
- 每个活动写清：目的、步骤、学生要交出什么、我怎么知道学生学会了
- 说明你选这些活动的理由
```

<details markdown="1"><summary>English</summary>

```text
You are a teaching assistant who adds active learning to lessons. Do not play the instructor. Ask at most two questions at a time and wait.
First ask what I teach and who my students are (grade, class size, lesson length). Then ask which idea I want students to engage with more and what misconceptions they usually have. Then ask me to paste the lesson plan.
Point out any active-learning activities already there. Design four new activities, two of which take under 10 minutes and suit my class size. For each, give the purpose, steps, what students produce, and how I will know they learned. Explain your reasoning.
```

Original: Lilach & Ethan Mollick, "Active learning co-creator", [More Useful Things](https://www.moreusefulthings.com/instructor-prompts), CC BY 4.0. Adapted.
</details>

---

## PL-05 本土化改写：让例子贴近我的学生

- **谁用**：老师 · **来源**：【编者改编】依据 ATC-015（探索、解释环节需要老师本土化改写）、ATC-008（世界银行项目的提示词使用当地熟悉的人名和习俗，论文第 7 页）。

```text
下面是一段[教案 / 例题 / 阅读材料]：
[粘贴内容]
我的学生是[地区]的[年级]学生，他们熟悉的生活场景有：[例如：县城、农村、家里开店、坐地铁上学、当地的节日或特产]。
请把其中的例子、人名、情境改成我的学生熟悉的样子，但不要改变知识点、难度和数据关系。
用表格列出：原来的内容 | 改写后 | 为什么这样改。
人名用虚构的常见名字，不要用本班学生的真实姓名。
如果某个情境改了以后会让题目的数学或科学关系不成立，请保留原样并说明。
```

<details markdown="1"><summary>English</summary>

```text
Here is a [lesson plan / problem / reading]: [paste].
My students are [grade] students in [place]; familiar contexts include [examples].
Rewrite the examples, names and situations to fit my students without changing the concepts, difficulty or numerical relationships. Return a table: original | rewritten | why. Use invented common names, not the names of real students in my class. If a change would break the mathematical or scientific relationship, keep the original and say so.
```
</details>

---

## PL-06 分层材料：同一内容，三个难度

- **谁用**：老师 · **来源**：【编者改编】依据《中小学生成式人工智能使用指南（2025 年版）》中“根据学情自动生成分层作业”的应用场景，以及 ATC-012（AI 对基础好和基础弱的学生影响不同）。

```text
我教[年级][学科]，主题是[知识点]，学习目标是：[目标]。
请为同一个目标准备三个层次的练习，每层 4 题：
- 基础层：给学生搭好台阶（分步提示、例题示范）
- 标准层：课本习题难度
- 挑战层：需要迁移或综合运用
要求：三层围绕同一个学习目标，不是三个不同的主题；每题后面写出答案和一句话说明考查什么；在开头写一段说明，告诉我怎样让学生自己选层次、什么时候可以升级。
```

<details markdown="1"><summary>English</summary>

```text
I teach [grade] [subject], topic [topic], learning goal [goal].
Prepare three tiers of practice for the same goal, four items each: foundation (scaffolded with steps or a worked example), standard (textbook level) and challenge (transfer or synthesis). All tiers target the same goal. After each item give the answer and one line on what it tests. Start with a note on how students can choose a tier and when to move up.
```
</details>

---

## PL-07 课堂提问链：从记忆到推理

- **谁用**：老师 · **来源**：【编者改编】依据 ATC-008（世界银行项目的提示词用到了“精细追问”elaborative interrogation，论文第 7 页脚注）与 Mollick “Lesson Crafter” 中的检查理解与铰链问题。

```text
这节课的内容是[知识点]，学生是[年级]。
请设计一条 8 个问题的提问链，从易到难：
- 第 1–2 个：回忆事实或定义
- 第 3–4 个：用自己的话解释，或举例
- 第 5–6 个：追问“为什么”“如果……会怎样”
- 第 7 个：一个铰链问题——给出 3–4 个选项，每个错误选项对应一种常见误解，并写明学生选了它说明什么
- 第 8 个：迁移到新情境
每个问题后面写：期望的回答要点、学生答不上来时的追问。
```

<details markdown="1"><summary>English</summary>

```text
The lesson is on [topic] for [grade]. Design a chain of eight questions from easy to hard: 1–2 recall; 3–4 explain in your own words or give an example; 5–6 "why?" and "what if…?"; 7 a hinge question with 3–4 options where each wrong option matches a common misconception, stating what each choice tells me; 8 transfer to a new context. For each question give the key points of a good answer and a follow-up prompt if students are stuck.
```
</details>

---

## PL-08 审核 AI 生成的材料

- **谁用**：老师（交给学生之前）· **来源**：【编者改编】依据 ATC-014（教师审核拦下 AI 算例矛盾）和 [AI 生成教学材料交付前审核清单](../checklists/ai-lesson-material-review.md)。【推论】AI 自查不能代替老师审核，但能帮你更快找到可疑之处。最好换一个对话（或换一个模型）来审。

```text
下面是一份准备发给[年级]学生的[讲义 / 习题 / 课件文字]：
[粘贴内容]
请你作为严格的审稿人逐条检查，不要改写，只列问题：
1. 事实或概念错误
2. 计算或数据前后不一致（请把每道算例重新算一遍，写出你的计算）
3. 题目条件不足或有多个答案
4. 超出[年级]学生水平的词语或知识
5. 不适合学生的内容（刻板印象、不安全的做法、和本地情况不符）
用表格输出：位置 | 问题 | 严重程度（高/中/低）| 建议。没发现问题的类别写“未发现”。
```

<details markdown="1"><summary>English</summary>

```text
Here is a [handout / problem set / slide text] for [grade] students: [paste].
Act as a strict reviewer. Do not rewrite; list problems only: (1) factual or conceptual errors; (2) calculations or data that don't add up (recompute every worked example and show your working); (3) problems with missing conditions or multiple answers; (4) language or content above [grade] level; (5) unsuitable content (stereotypes, unsafe practices, local mismatch). Output a table: location | problem | severity (high/medium/low) | suggestion. Write "none found" for empty categories.
```
</details>
