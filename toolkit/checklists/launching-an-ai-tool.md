# 上线 AI 学习工具前的检查清单

> 对应模式 [P01 教会用法](../../patterns/P01-teach-usage-not-just-access.md)、[P02 护栏导师](../../patterns/P02-guardrailed-tutor-hints-not-answers.md)、[P05 撤掉 AI 再测一次](../../patterns/P05-test-without-ai.md)

【编者改编】这份清单由编者根据多个案例整理。每一项后面注明依据的案例，方便你回去看原文。

## A. 工具本身

- [ ] 用“直接告诉我答案”连问五次，确认它不会松口。（ATC-007）
- [ ] 提示词里放了你写的标准解答或参考材料，减少 AI 出错。（ATC-007、003、010）
- [ ] 提示词保持简短，用两三段示例对话说明“好的引导”。（ATC-006）
- [ ] 学生不能整段粘贴题目或代码，或者粘贴后 AI 仍只给提示。（ATC-012）
- [ ] 换模型后重新测试。（ATC-006）

## B. 教会学生用

- [ ] 准备了两三条可复制的提示词：当导师、出题批改、核查 AI。见 [三封指导邮件](../student-guidance/uai-three-emails.md)。（ATC-018）
- [ ] 在学生动机强的时间点推送，例如考前、作业开始时。（ATC-018）
- [ ] 第一次在课上用：教师介绍主题、给出建议提示词，学生当场上手。（ATC-008：每次课开始时教师给出建议提示词，学生两人一组与 AI 互动）
- [ ] 教师在场巡视，随时补充提示词。（ATC-008）
- [ ] 不只发一份书面使用手册就结束。（ATC-019：只有手册和一封提醒邮件时，44.4% 的学生从未使用）

## C. 评价

- [ ] AI 练习之后安排一次**不用 AI** 的同类检测。（ATC-007、003）
- [ ] 不用学生借助 AI 完成的作业成绩来判断 AI 是否有效。（ATC-007、012）
- [ ] 如果有学校常规考试，把它当作外部检验。（ATC-008）
- [ ] 满意度、使用率、学习效果分开看。（ATC-019、014）

## D. 跟踪

- [ ] 能看到使用日志：多少学生用过、用了几次。（ATC-019、013）
- [ ] 每周抽看一批对话，见 [每周对话记录抽查流程](../process/chat-log-review-routine.md)。（ATC-004、006）
- [ ] 留意谁没用、谁用得最多，差距是不是在扩大。（ATC-012、008、013）

## E. 隐私与告知

- [ ] 提前告诉学生：谁会看对话记录、用来做什么、存多久。（ATC-004）
- [ ] 教学生不在对话中透露个人敏感信息。（ATC-002）
- [ ] 学生是未成年人时，遵守学校和当地的数据保护规定。

---

## English version

**A. The tool**: refuses to give answers after five requests (ATC-007); prompt includes your worked solutions or materials (ATC-007, 003, 010); prompt is short with two or three example dialogues (ATC-006); pasting whole problems still gets hints only (ATC-012); re-test after any model change (ATC-006).

**B. Teach usage**: two or three copy-paste prompts — tutor, quiz-and-correct, verify the AI ([three emails](../student-guidance/uai-three-emails.md), ATC-018); send them when motivation is high (ATC-018); first use in class: introduce the topic, give suggested prompts, students start on the spot (ATC-008); circulate and add prompts (ATC-008); never stop at a written manual (ATC-019: 44.4% never used it).

**C. Assessment**: an AI-free check after AI practice (ATC-007, 003); do not judge AI by AI-assisted work (ATC-007, 012); use regular school exams as an external check (ATC-008); keep satisfaction, usage and learning separate (ATC-019, 014).

**D. Monitoring**: usage logs (ATC-019, 013); weekly sample of chats ([routine](../process/chat-log-review-routine.md), ATC-004, 006); watch who doesn't use it and whether gaps widen (ATC-012, 008, 013).

**E. Privacy**: tell students who reads chats, why and for how long (ATC-004); teach them not to share sensitive data (ATC-002); follow local rules for minors.
