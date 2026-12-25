# 进阶路线：提示词之后做什么

> [从这里开始](start-here.md) · English summary at the end.

会写提示词只是起点。下一步不是更复杂的工具，而是**把 AI 放进教学设计里**。

【编者改编】这条路线是编者根据本库案例和教学模式整理的建议，**不是研究结论**，也没有经过实证检验。不必按顺序走完，从适合你的地方开始。

<div id="atc-roadmap" markdown="1">

**5 题自测**（在网站上可以点选）：从上往下看，第一个回答“还没有”的问题，就是建议你开始的阶段。

1. 你用 AI 备过课或出过题，并且自己核对过内容吗？→ 阶段 1
2. 你教过学生怎么用 AI，并安排过不用 AI 的检查吗？→ 阶段 2
3. 你给学生配过带自己材料和护栏的助手，并做过压力测试吗？→ 阶段 3
4. 你根据对话记录或对照结果改过教学吗？→ 阶段 4
5. 你的教研组有共用的材料和使用规则吗？→ 阶段 5

</div>

| 阶段 | 做什么 | 依据有多扎实 |
|---|---|---|
| 1 会用 | 自己用 AI 备课、出题 | P04，中等 |
| 2 教学生用、改评价 | 教用法，分清哪些任务不用 AI | P01 中等，P05 较强 |
| 3 配课程助手 | 放入材料和护栏，给学生用 | P02 较强 |
| 4 用证据改教学 | 看记录、做小对照 | P06，初步 |
| 5 带团队、定规则 | 共用材料和规范 | 本库依据最少 |

把“改评价”放在“配助手”前面，是因为不管老师搭不搭工具，学生都可能已经在用 AI。

## 阶段 1：会用

- **两周任务**：挑一节下周要上的课，用 [PL-01](../toolkit/prompt-library/01-lesson-planning.md) 出初稿，再用 [PL-08](../toolkit/prompt-library/01-lesson-planning.md) 审一遍。记下用时和你改掉的地方。
- **怎么算做到了**：比平时省时间，而且你能说出 AI 错在哪。如果没省时间，换一类任务（出题、分层材料）再试。
- **工具**：[提示词速查](../toolkit/prompt-library/browse.md) · [P04 AI 出初稿](../patterns/P04-ai-drafts-teacher-localizes.md)

## 阶段 2：教学生用、改评价

- **两周任务**：上一次 [AI 素养第一课](../toolkit/lessons/ai-literacy-first-lesson.md)，教学生一条“导师式”提示词；写清本课程哪些任务能用 AI；安排一次不用 AI 的小测。
- **怎么算做到了**：不用 AI 的小测没有比以前差。一次小测说明不了因果，只能发现明显的问题。
- **工具**：[三封指导邮件](../toolkit/student-guidance/uai-three-emails.md) · [作业与评价改造指南](../toolkit/assessment/assessment-redesign.md) · [课程 AI 使用说明](../toolkit/policies/course-ai-use-statement.md)
- **证据**：[P01 教会用法](../patterns/P01-teach-usage-not-just-access.md) · [P05 撤掉 AI 再测一次](../patterns/P05-test-without-ai.md)

## 阶段 3：配课程助手

不是每位老师都需要这一步。小学阶段学生不能独自使用开放式生成功能，请由老师操作。

- **两周任务**：选一个单元，用 [护栏导师模板](../toolkit/prompts/guardrailed-tutor.md) 配一个助手；先按 [模型评测](../model-eval/teacher-eval-protocol.md) 打分，再开放给一个班。
- **怎么算做到了**：第 7、8、9 题没有 0 分；对话记录里多数学生在说自己的思路，而不是只要答案。
- **工具**：[上线检查清单](../toolkit/checklists/launching-an-ai-tool.md) · [在线评分表](../model-eval/scoresheet.md)
- **案例**：[ATC-004 悉尼大学生物课](../cases/higher-ed/004-au-sydney-biology-cogniti-agents.md) · [ATC-006 哈佛 CS50](../cases/lifelong/006-us-cs50-duck-ai-teaching-assistant.md)

## 阶段 4：用证据改教学

- **两周任务**：抽读一批对话记录（去掉姓名），找出 3 个共同卡点，改一处教学；或做一个两个班、两种做法的小对照。
- **怎么算做到了**：你能说清改了什么、对谁有用、对谁没用。没看出差别也是结果。
- **工具**：[对话记录抽查流程](../toolkit/process/chat-log-review-routine.md) · [PL-63 小试点计划](../toolkit/prompt-library/07-pd-reflection.md)
- **证据**：[P06 对话记录当学情数据](../patterns/P06-chat-logs-as-learning-data.md) · [怎么读懂证据](reading-evidence.md)

## 阶段 5：带团队、定规则

- **两周任务**：办一次 [教研工作坊](../toolkit/pd/teacher-workshop-kit.md)，定下一份共用的提示词清单和课程使用说明。
- **怎么算做到了**：换一位老师也能照着做。
- **工具**：[选型清单](../toolkit/checklists/choosing-an-ai-tool.md) · [家长信](../toolkit/communication/parent-letter.md)

做完任何一步，欢迎写一篇 [实践笔记](../practice-notes/README.md)，没成功的也值得写。

## 前沿观察：智能体

让 AI 自动完成多步任务（批量生成材料、自动跟进学生）正在出现，但本库里可直接参照的教师侧证据很少，**暂不列为一个阶段**。如果要试，先限定在不接触学生数据、结果由老师逐项审核的备课任务上。

## 和 UNESCO 框架的关系

UNESCO 教师 AI 能力框架分“习得、深化、创造”三级，并说明能力发展不是线性的（见 [对应表](../docs/frameworks/unesco-ai-cft.md)）。本路线是按教学任务划分的，和三级不一一对应。

## English summary

A curator-suggested path beyond prompts, not a research finding: (1) use AI for your own preparation and check it; (2) teach students how to use it and redesign assessment with AI-free checks; (3) optionally configure a guardrailed course assistant and stress-test it; (4) revise teaching from chat logs or small comparisons; (5) share materials and rules with your team. Each stage has a two-week task and a check. Skipping stages is fine. Agentic AI is left as something to watch, given how little teacher-side evidence this library has.
