# ② 出题与测评

> [提示词库](README.md) · 对应模式 [P05 撤掉 AI 再测一次](../../patterns/P05-test-without-ai.md) · 配套 [作业与评价改造指南](../assessment/assessment-redesign.md)

【出处】ATC-007 中有 AI 时练习成绩提高 48%，撤掉 AI 后考试成绩比对照组低 17%。所以这一类提示词有两种用途：一是帮老师更快出好题；二是专门准备**不用 AI 的检测题**，用来确认学生自己学会了。

【提醒】正式考试试题不要输入 AI 工具（《中小学生成式人工智能使用指南（2025 年版）》）。可以用练习题、改写过的题，或只描述考查目标。

---

## PL-10 诊断小测

- **谁用**：老师 · **来源**：【编者翻译并改编】Mollick “Quiz Creator”（CC BY 4.0）。改动：译成中文；加入“每个错误选项对应一种误解”的要求（ATC-007 把常见错误写进提示词的做法）。

```text
你是一位擅长测评的助教。一次只问我 2 个问题，问完等我回答，不要提前出题。
先问：我教什么主题？学生是什么年级？
等我回答后再问：学生在这个主题上必须掌握的 2–3 点是什么？他们常卡在哪里？
然后出一份小测：5 道选择题 + 2 道开放题，从易到难。
要求：
- 既考记忆，也考应用，不要只考难点
- 每个错误选项都要“像真的”，并对应一种常见误解；不用“以上都对”，不用否定式题干
- 开放题要求学生用自己的话解释，并包含一个元认知问题（例如：你为什么这样想？你做了什么假设？）
- 最后附答案，并写明每个错误选项对应的误解
```

<details markdown="1"><summary>English</summary>

```text
You are a teaching assistant and assessment expert. Ask me at most two questions at a time and wait; do not write questions yet.
First ask the topic and the students' level. Then ask the 2–3 things students must understand and where they get stuck.
Then write a quiz: five multiple-choice and two open-ended questions, easiest to hardest. Test both recall and application, not just sticking points. Every wrong option must be plausible and match a common misconception; no "all of the above" and no negative stems. Open questions ask students to explain in their own words and include a metacognitive prompt (why do you think this? what are you assuming?). Add an answer key that names the misconception behind each wrong option.
```

Original: Lilach & Ethan Mollick, "Quiz Creator", [More Useful Things](https://www.moreusefulthings.com/instructor-prompts), CC BY 4.0. Adapted.
</details>

---

## PL-11 用学生的真实错误做干扰项

- **谁用**：老师 · **来源**：【编者改编】依据 ATC-007、ATC-003（把常见错误写进提示词）。

```text
下面是这道题和我收集到的学生错误答案（已去掉姓名）：
题目：[题目]
正确答案：[答案]
学生的错误答案：[错误 1]；[错误 2]；[错误 3]……
请：
1. 把这些错误归成 3–4 类，说明每类背后的误解
2. 把这道题改成一道选择题，用这几类误解做干扰项
3. 再写一道考查同一知识点、但情境不同的选择题，干扰项同样对应这些误解
4. 写出学生选每个干扰项时，老师可以怎么追问
```

<details markdown="1"><summary>English</summary>

```text
Here is a problem and the wrong answers I collected (anonymised). Problem: [ ]. Correct answer: [ ]. Wrong answers: [ ].
(1) Group the errors into 3–4 types and name the misconception behind each. (2) Turn the problem into a multiple-choice item using these misconceptions as distractors. (3) Write a second item on the same idea in a different context, with distractors matching the same misconceptions. (4) For each distractor, suggest a follow-up question I can ask a student who chose it.
```
</details>

---

## PL-12 不用 AI 的同类检测题

- **谁用**：老师 · **来源**：【编者改编】依据 [P05 撤掉 AI 再测一次](../../patterns/P05-test-without-ai.md)、ATC-007（练习后的闭卷考试）、ATC-003（后测由独立于 AI 设计者的成员命题）。

```text
学生这周用 AI 导师练习了下面这些题：
[粘贴练习题]
请出一份 10 分钟、不用任何设备的检测，用来判断学生自己是否学会了：
- 4 道题，考查和练习题相同的知识与方法，但数字、情境或问法不同，不能靠记住练习题的答案来做
- 至少 1 道要求写出理由或步骤
- 不要出练习题里没有练过的新方法
附答案和评分要点（每题哪些步骤给分）。
```

<details markdown="1"><summary>English</summary>

```text
This week students practised these problems with an AI tutor: [paste].
Write a 10-minute, device-free check of whether they learned it themselves: four items testing the same knowledge and methods with different numbers, contexts or wording, so memorised answers won't help; at least one asks for reasoning or steps; no methods they haven't practised. Include answers and a marking guide.
```
</details>

---

## PL-13 铰链问题

- **谁用**：老师 · **来源**：【编者改编】铰链问题（hinge question）是课中用来决定“接着讲还是回头补”的一道快速诊断题；Mollick “Lesson Crafter” 也要求使用。

```text
这节课讲到[知识点]的[哪个环节]时，我需要一道铰链问题，判断全班能否继续往下学。
要求：
- 学生在 1 分钟内能作答（选择题，4 个选项）
- 每个错误选项对应一种具体误解，学生选错时我立刻知道他错在哪
- 不能靠猜或排除法轻松答对
请给我 2 道备选，并写出：如果超过三分之一的学生选了某个错误选项，我接下来 5 分钟可以怎么做。
```

<details markdown="1"><summary>English</summary>

```text
At the point in the lesson where I teach [step of topic], I need a hinge question to decide whether the class can move on. It must take under a minute (four options); each wrong option maps to a specific misconception; it can't be answered by guessing or elimination. Give me two options, and for each, what I could do in the next five minutes if over a third of the class picks a particular wrong answer.
```
</details>

---

## PL-14 评分量规

- **谁用**：老师 · **来源**：【编者改编】依据 ATC-004（把评分标准交给 AI 做提交前反馈）和本库 [AI 融合教案评分量规](../rubrics/ai-integrated-lesson-plan-rubric.md) 的结构。

```text
作业是：[作业说明]，学生是[年级]，学习目标是：[目标]。
请起草一份评分量规：
- 4–5 个维度，每个维度直接对应一个学习目标
- 每个维度 4 个等级，每级写出“看得见的表现”（学生作品里能找到的证据），不要只写“好、较好、一般”
- 每个维度给出权重
- 最后写 2 个“容易误判”的提醒（例如：文字流畅但论证空洞）
如果作业允许使用 AI，加一个维度评价“学生对 AI 内容的判断和修改”。
```

<details markdown="1"><summary>English</summary>

```text
The assignment is [description], for [grade], with learning goals [goals]. Draft a rubric: 4–5 criteria, each tied to a learning goal; four levels per criterion, each described by observable evidence in student work rather than "good/fair/poor"; a weight for each criterion; two warnings about common misjudgements (e.g. fluent but empty argument). If AI use is allowed, add a criterion on the student's judgement about and revision of AI content.
```
</details>

---

## PL-15 一题多变

- **谁用**：老师 · **来源**：【编者改编】依据 ATC-018（第二封指导邮件“出题后再给一道变式题”）。

```text
原题：[题目和答案]
请写 5 道变式题，考查同一知识点，但每道只改变一个地方，并说明改了什么、难度变化：
1. 换数字
2. 换情境
3. 已知和所求互换
4. 增加一个干扰条件
5. 需要多走一步
每题附答案。最后检查一遍：每道题的条件是否充分、答案是否唯一。
```

<details markdown="1"><summary>English</summary>

```text
Original problem: [problem and answer]. Write five variants on the same idea, each changing one thing (state what changed and how difficulty shifts): 1 new numbers; 2 new context; 3 swap given and unknown; 4 add a distracting condition; 5 require one extra step. Give answers, then check that each problem has sufficient conditions and a unique answer.
```
</details>

---

## PL-16 开放题与评分要点

- **谁用**：老师 · **来源**：【编者改编】依据 ATC-018（增益集中在需要结构化推理的开放题）。

```text
请为[年级][学科]的[知识点]写 3 道开放题，要求学生解释、比较或论证，而不只是计算或回忆。
每道题写出：
- 一个满分回答应包含的 3–4 个要点
- 一个“看起来不错但其实不够”的回答示例，并说明缺了什么
- 给分细则（每个要点几分）
```

<details markdown="1"><summary>English</summary>

```text
Write three open-ended questions on [topic] for [grade] [subject] that require explaining, comparing or arguing, not just calculation or recall. For each give: the 3–4 points a full-mark answer contains; an example answer that looks good but falls short, and what it lacks; and a point allocation.
```
</details>
