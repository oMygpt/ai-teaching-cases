# 作业与评价改造指南：有了 AI 之后，怎么知道学生学会了

> 对应模式 [P05 撤掉 AI 再测一次](../../patterns/P05-test-without-ai.md)、[P02 护栏导师](../../patterns/P02-guardrailed-tutor-hints-not-answers.md)、[P06 对话记录](../../patterns/P06-chat-logs-as-learning-data.md) · 配套：[课程 AI 使用说明模板](../policies/course-ai-use-statement.md)

【编者改编】这份指南由编者整理。“两轨”框架来自悉尼大学的公开做法，具体改法依据本库案例，每条后面注明来源。

## 核心判断

【出处】本库证据最强的几个案例都说明：**学生用 AI 时的表现，不能代表学生自己学会了。**

- ATC-007：有 AI 时练习成绩提高 48%；撤掉 AI 后，考试成绩比对照组低 17%。
- ATC-012：完全照交 AI 代码不影响当前题目的成绩，但之后所有题目的成绩都下降；能用 AI 的学生还高估了自己的水平。
- ATC-019：AI 组满意度达 3.95/5，但成绩与对照组没有差异。

【推论】所以，作业改造要先回答一个问题：**这项任务是用来检验学会了没有，还是用来帮助学生学？**

## 两轨框架

悉尼大学把评估分成两条“轨道”（two-lane approach，[说明](https://educational-innovation.sydney.edu.au/teaching@sydney/?p=21264)、[2024 年 11 月公告](https://www.sydney.edu.au/news-opinion/news/2024/11/27/university-of-sydney-ai-assessment-policy.html)）：

| | 第一轨：安全评估 | 第二轨：开放评估 |
|---|---|---|
| 目的 | 确认学生**自己**达到了学习目标 | 帮助学生学习，包括学会用 AI |
| AI | 不能用，在受监督的环境下完成 | 允许使用，老师教怎么用好 |
| 形式 | 课堂测验、闭卷考试、口试、现场操作、答辩 | 项目、报告、练习、草稿、探究任务 |
| 对应本库三档 | A 不用 AI | B 按指定方式用 / C 可以自由用 |

【出处】据悉尼大学 2024 年 11 月的公告，从 2025 年第一学期起，学校把评估的默认规则改为允许使用 AI，考试、学期内测验以及任课教师另行规定的除外。

## 五步改造

**第 1 步：列清单。** 把一学期所有的作业和考试列出来，写上占比。

**第 2 步：标轨道。** 每一项问自己：如果学生让 AI 代做，我还能从结果里看出他会不会吗？看不出来，而这一项又要用来判断学会了没有，就把它放到第一轨，或者给它配一项第一轨的检查。

**第 3 步：保证第一轨够用。** 每个关键学习目标，至少要有一项不用 AI 的检查：

| 改法 | 例子 | 依据 |
|---|---|---|
| AI 练习之后，安排一次不用 AI 的同类题小测 | 练习课用 AI 导师，下一节课 10 分钟闭卷小测 | ATC-007、ATC-003 |
| 当面讲解自己的作业 | 抽几位学生用 3 分钟讲自己的代码或解题思路 | ATC-012 建议用口头讲解或不借助 AI 的小测，帮学生校准对自己的判断 |
| 用学校常规考试做外部检查 | 看 AI 辅导后期末考试有没有变化 | ATC-008（第三学期常规考试 +0.21 SD）、ATC-018（期末考试） |

**第 4 步：改造第二轨。** 允许用 AI 的任务，评分重点从“成品”移到“过程和判断”：

| 改法 | 例子 | 依据 |
|---|---|---|
| 提交前按评分标准用 AI 自查 | 把评分标准和优秀反馈示例交给 AI，学生提交前先自查一次 | ATC-004 |
| 提交与 AI 的讨论记录 | 交一次“和 AI 讨论错题”的记录，计少量平时分 | ATC-019（编者推论） |
| 写 AI 使用说明 | 用了什么、做什么、自己改了什么（模板见 [课程 AI 使用说明](../policies/course-ai-use-statement.md)） | 【推论】 |
| 评“对 AI 的判断” | 让学生指出 AI 回答中的错误或不足，并说明理由 | ATC-002、ATC-018 |
| 规定用法 | “请 AI 讲解，不请 AI 代写”；必要时在课程工具里关闭粘贴 | ATC-012 |

**第 5 步：调整占比，告诉学生。** 第一轨的占比要足以确认学习目标。把每项任务的轨道写进课程说明，第一节课就讲。

## 常见问题

- **“全部改成闭卷考试行不行？”** 【推论】这样能确认学会了没有，但学生没有机会学会用 AI，也失去了项目、写作这些更真实的任务。两轨的意义在于两者都有。
- **“用 AI 检测工具抓代写行不行？”** 【推论】本库还没有案例检验检测工具的效果。ATC-012 用的是“提交代码与 ChatGPT 生成代码的相似度”这一研究方法，是用来分析数据的，不是用来处罚学生的。与其抓代写，不如把需要确认的学习目标放进第一轨。
- **“护栏 AI 是不是就不用担心了？”** 【出处】ATC-007 中带护栏的 GPT Tutor 消除了考试下降，但也没有带来正向效果。仍然需要不用 AI 的检查。

---

## English version

**The key question.** Performance with AI is not learning. ATC-007: practice scores rose 48% with an unguarded AI, but on the AI-free exam those students scored 17% below controls. ATC-012: copying AI code did not hurt the current task but lowered later scores, and AI users overestimated what they had learned. ATC-019: satisfaction was 3.95/5 with no difference in scores. So first ask of each task: does it *verify* learning, or *support* it?

**Two lanes** (University of Sydney). Lane 1, *secure*: supervised and AI-free, to confirm each student meets the learning outcomes (tests, exams, orals, practicals). Lane 2, *open*: AI allowed and taught, for learning (projects, reports, practice, drafts). These map to our tiers A and B/C.

**Five steps.**

1. List every assessment and its weight.
2. Assign a lane. If AI could do the task and you could no longer tell whether the student can, either move it to lane 1 or pair it with a lane-1 check.
3. Make sure lane 1 is sufficient. Every key outcome needs at least one AI-free check: a short closed quiz after AI practice (ATC-007, ATC-003); a three-minute oral explanation of one's own work (ATC-012); regular school exams as an external check (ATC-008, ATC-018).
4. Redesign lane 2 to grade process and judgement: pre-submission AI feedback against the rubric (ATC-004); a submitted AI chat on errors, lightly graded (ATC-019, curator inference); an AI-use note; asking students to critique an AI answer (ATC-002, ATC-018); prescribed use, such as "explain, don't write", optionally with pasting disabled (ATC-012).
5. Set the weights and tell students in the first class.

**FAQ.** Making every assessment a closed exam confirms learning but gives up authentic tasks and the chance to learn to use AI. AI detectors have not been tested in any case in this library; put the outcomes that must be verified into lane 1 instead. A guardrailed tutor removed the exam penalty in ATC-007 but produced no positive effect, so AI-free checks are still needed.
