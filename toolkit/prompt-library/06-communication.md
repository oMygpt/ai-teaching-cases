# ⑥ 沟通与事务

> [提示词库](README.md) · 配套 [给家长的一封信](../communication/parent-letter.md)、[课程 AI 使用说明模板](../policies/course-ai-use-statement.md)

【出处】Gallup 与沃尔顿家族基金会 2025 年的调查中，每周使用 AI 的美国公立中小学教师自报平均每周节省 5.9 小时（[Gallup](https://news.gallup.com/poll/691967/three-teachers-weekly-saving-time.aspx)）。事务性写作是最容易省时间的地方。

【底线】不输入学生的真实姓名、成绩、家庭情况；对学生的评价由老师来写，AI 只帮忙整理和润色（《中小学生成式人工智能使用指南（2025 年版）》要求教师避免直接使用 AI 生成内容评价学生）。

---

## PL-50 给家长的通知

- **谁用**：老师 · **来源**：【编者改编】

```text
请帮我写一份给[年级]家长的通知，主题是：[例如：下周的研学活动 / 期中考试安排 / 课堂上使用 AI 工具]。
要点：
- [时间、地点、要做什么]
- [需要家长配合的事]
- [截止日期和联系方式]
要求：开头一句话说清楚是什么事；用短句和分条；不超过 300 字；语气礼貌、亲切，不用公文腔；最后单独一行列出需要家长回复或签字的内容。另外给一个适合发在班级群里的 80 字简短版。
```

<details markdown="1"><summary>English</summary>

```text
Write a notice to [grade] parents about [topic]. Key points: [when, where, what]; [what parents need to do]; [deadline and contact]. Open with one sentence that says what it is about; use short sentences and bullet points; under 250 words; polite and warm, not bureaucratic; end with a separate line on anything parents must reply to or sign. Also give an 80-word version for the class group chat.
```
</details>

---

## PL-51 学期评语：教师写要点，AI 只润色

- **谁用**：老师 · **来源**：【编者改编】依据《指南》对教师的要求：评价的内容来自老师的观察，AI 只负责把要点写顺。

```text
我会给你一位学生的观察要点（已匿名，用“该生”代替姓名）。请只根据这些要点写一段[100–150]字的学期评语，不要添加我没有提到的优点、缺点或事例，也不要替该生推测态度、品质或心情（例如要点里没写，就不要说“很认真”“有集体意识”）。
要点：
- 优点：[具体事例]
- 进步：[具体事例]
- 下学期可以努力的方向：[具体建议]
要求：先肯定，再提希望；具体，不用套话；语气温暖、真诚；称呼用“你”。
写完后，用一句话告诉我，评语里有没有哪句话不是来自我给的要点。
```

<details markdown="1"><summary>English</summary>

```text
I'll give you my observation notes on one student (anonymised as "the student"). Write a [100–150]-word end-of-term comment based only on these notes; add no strengths, weaknesses or examples I didn't mention, and don't infer attitudes, qualities or feelings. Notes: strengths [examples]; progress [examples]; next steps [suggestions]. Start with recognition, then hopes; be specific, warm and sincere, no clichés; address the student as "you". Afterwards, tell me in one sentence whether any line goes beyond my notes.
```
</details>

---

## PL-52 会议纪要

- **谁用**：老师、教研组长 · **来源**：【编者改编】依据《指南》中“校务智能化：快速起草会议纪要”的应用场景。

```text
下面是一次[教研会 / 年级组会]的记录（可能比较零散）：
[粘贴记录或语音转写]
请整理成会议纪要：
1. 会议基本信息（时间、参加人用角色表示，如“数学组 5 人”）
2. 讨论要点（每条一句话）
3. 决定事项
4. 待办事项：表格列出 事项 | 负责人（用角色）| 截止时间
5. 记录里含糊、需要会后确认的地方
只根据记录整理，不要补充记录里没有的内容。
```

<details markdown="1"><summary>English</summary>

```text
Here are rough notes from a [department / grade-team] meeting: [paste]. Turn them into minutes: (1) basic details (date; attendees by role); (2) discussion points, one line each; (3) decisions; (4) action items as a table: item | owner (by role) | due date; (5) anything unclear that needs confirming. Use only what's in the notes.
```
</details>

---

## PL-53 活动方案

- **谁用**：老师、班主任 · **来源**：【编者改编】依据《指南》中“结合学校特色与学生需求，推荐文化节、研学活动等主题方案”的应用场景。

```text
请帮我起草一份[活动类型，如：班级读书节 / 科学周 / 研学活动]的方案。
条件：[年级、人数]，时间 [日期和时长]，地点 [地点]，预算 [金额或“几乎没有”]，学校特色 [如：靠近湿地公园]。
目标：[希望学生得到什么]
请输出：活动名称（3 个备选）、目标、流程（按时间）、分工（按角色）、所需物品、安全预案、评价方式（学生交什么、怎么展示）。最后列出 3 个最可能出问题的环节和应对办法。
```

<details markdown="1"><summary>English</summary>

```text
Draft a plan for [activity] for [grade, number], on [date and length], at [venue], budget [amount], school context [e.g. near a wetland park], goals [what students should gain]. Output: three name options, goals, timed schedule, roles, materials, safety plan, and how students' work will be shown and assessed. End with the three things most likely to go wrong and how to handle them.
```
</details>

---

## PL-54 课程 AI 使用说明起草

- **谁用**：老师 · **来源**：【编者改编】依据 [课程 AI 使用说明模板（三档）](../policies/course-ai-use-statement.md)。

```text
请帮我为[课程名]（[年级]）起草一份“AI 使用说明”。我的作业和考试如下：
[列出每项任务和占比]
请按三档给每项任务定档并说明理由：
- A 不用 AI（检验学会了没有，例如课堂测验、闭卷考试）
- B 按指定方式用（例如只能请 AI 讲解、出题，不能代写）
- C 可以自由用，但要说明怎么用
然后写出：总体原则（一句话）、每项任务的档位表、学生如何说明自己用了 AI（三行格式）、推荐的三种用法、违规情形、隐私提醒。语言要让[年级]学生一读就懂。
如果我们学校有统一规定，我会补充，请以学校规定为准：[粘贴学校规定，可选]
```

<details markdown="1"><summary>English</summary>

```text
Draft an AI-use statement for [course] ([level]). My assessments: [list with weights]. Assign each to a tier with reasons: A no AI (verifies learning: quizzes, closed exams); B AI only as specified (e.g. explanations and quizzing, no ghostwriting); C open use with disclosure. Then write a one-line principle, the tier table, a three-line disclosure format, three recommended uses, what counts as misconduct, and a privacy reminder, in language [level] students understand. School policy, if any, takes precedence: [paste].
```
</details>
