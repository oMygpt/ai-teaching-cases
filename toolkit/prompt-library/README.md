# 提示词库：老师拿来就能用

> 共 66 条，按老师的工作场景分成 9 类。**[提示词速查页](browse.md)**可以搜索、填空后直接复制；[组合用法](workflows.md)把几条串成一件完整的事。每条都可以一键复制，并写明来源、依据和用前要改的地方。English: each prompt has an English version, folded under it.

## 先看这五条用法

1. **把方括号换成你自己的内容**：`[学科]`、`[年级]`、`[知识点]`、`[学生常见错误]`。换得越具体，效果越好。
2. **给它你的材料**：教材片段、标准解答、评分标准、往年题目。不给材料，AI 就只能凭“印象”回答，出错更多。ATC-003、ATC-007 都把老师写好的标准解答放进了提示词。
3. **给学生用的提示词，要写明“不给答案”**：无护栏的 AI 让练习成绩上升、考试成绩下降（ATC-007）。护栏要放进系统提示词或学生每次的开场白。
4. **不输入敏感信息**：学生姓名、成绩、身份证号、正式考试试题都不要输入 AI 工具。中国教育部基础教育教学指导委员会的《中小学生成式人工智能使用指南（2025 年版）》对此有明确要求。用化名，用改写过的题。
5. **AI 出的东西，老师把关**：事实、算例、对学生的评价，都由老师最后决定（[P04](../../patterns/P04-ai-drafts-teacher-localizes.md)）。《指南》也要求教师避免直接使用 AI 生成内容评价学生。

## 目录

| 类别 | 提示词 |
|---|---|
| [① 备课](01-lesson-planning.md) | PL-01 一节课的完整设计 · PL-02 把难概念讲清楚 · PL-03 预判学生的错误概念 · PL-04 加入主动学习活动 · PL-05 本土化改写 · PL-06 分层材料 · PL-07 课堂提问链 · PL-08 审核 AI 生成的材料 |
| [② 出题与测评](02-questions-assessment.md) | PL-10 诊断小测 · PL-11 用常见错误做干扰项 · PL-12 不用 AI 的同类检测题 · PL-13 铰链问题 · PL-14 评分量规 · PL-15 一题多变 · PL-16 开放题与评分要点 |
| [③ 反馈与批改](03-feedback.md) | PL-20 教师批改助手（匿名、教师终审）· PL-21 按评分标准的提交前自查 · PL-22 导师式反馈，不代写 · PL-23 找一批作业的共性问题 · PL-24 读对话记录找卡点 · PL-25 写给学生的反馈语气调整 |
| [④ 给学生用](04-student-tutor.md) | PL-30 护栏导师（系统提示词）· PL-31 先了解你，再一步步引导 · PL-32 考前练习 · PL-33 弄懂一个概念 · PL-34 作业求助三选一 · PL-35 请 AI 讲解，不请 AI 代写 · PL-36 提取练习 · PL-37 追问“为什么” · PL-38 核查 AI 的回答 · PL-39 考前三封指导信 |
| [⑤ 课堂活动与思维训练](05-activities.md) | PL-40 学生当老师，教 AI · PL-41 唱反调 · PL-42 事前验尸 · PL-43 用故事检验概念 · PL-44 文本细读“四个 A” · PL-45 角色模拟 + 量表反馈 · PL-46 结对练习课的开场 · PL-47 辩论陪练 |
| [⑥ 沟通与事务](06-communication.md) | PL-50 给家长的通知 · PL-51 学期评语（教师写要点，AI 只润色）· PL-52 会议纪要 · PL-53 活动方案 · PL-54 课程 AI 使用说明起草 |
| [⑦ 教研与自我提升](07-pd-reflection.md) | PL-60 课后反思 · PL-61 设计你自己的 AI 助教 · PL-62 设计你自己的 AI 导师 · PL-63 试点计划 · PL-64 攻破你的 AI 助手 · PL-65 读一篇研究 |
| [⑧ 分学科](08-subjects.md) | PL-70 数学一题讲透 · PL-71 理科情境引入 · PL-72 探究实验设计 · PL-73 语文阅读提问 · PL-74 作文修改教练 · PL-75 外语情境对话 · PL-76 辨析史料 · PL-77 编程调试 · PL-78 高校选题追问 · PL-79 项目式学习 |
| [⑨ 差异化支持与班级工作](09-inclusion-class.md) | PL-80 易读版改写 · PL-81 特殊需要活动调整 · PL-82 拓展任务 · PL-83 家长沟通预演 · PL-84 主题班会 · PL-85 多语词汇支架 |

## 来源与许可

| 标记 | 含义 | 许可 |
|---|---|---|
| 【原文】 | 逐字引自已发表研究的附录 | 版权归原作者，这里是附出处的引用 |
| 【编者翻译并改编】Mollick | 改编自 Lilach Mollick 与 Ethan Mollick 的提示词库（[More Useful Things](https://www.moreusefulthings.com/prompts)，沃顿商学院 Generative AI Labs）。编者翻译成中文、压缩篇幅，并按本库案例做了调整，每条写明改了什么 | 原提示词为 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，改编版同样按 CC BY 4.0 发布 |
| 【编者翻译并改编】LearnLM | 改编自 Google 的 LearnLM 系统指令示例（google-gemini/cookbook，Copyright Google LLC）。英文原文附在每条下面 | [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0) |
| 【编者改编】 | 编者根据本库案例或文件描述的做法编写；原文没有公开提示词时，只还原它描述过的组成部分 | CC BY 4.0 |

我们核对过但**没有收录原文**的：哈佛 PS2 物理 AI 导师（ATC-003）的系统提示词作为论文补充材料发表，许可为 CC BY-NC-ND，不允许改编，所以只在 [护栏导师模板](../prompts/guardrailed-tutor.md) 里引用它描述的设计原则。世界银行尼日利亚项目（ATC-008）的论文只描述了提示词的设计原则（第 7 页），没有公开提示词全文。

## 用了以后

- 这些提示词**没有经过实证检验**，除非注明了出自某项研究。在一个班先试，并安排一次不用 AI 的检查（[P05](../../patterns/P05-test-without-ai.md)）。
- 同一条提示词，换一个模型效果可能不同。换模型前先按 [老师自己的模型评测](../../model-eval/teacher-eval-protocol.md) 测一下。
- 改出了更好的版本？欢迎用 [实践笔记](https://github.com/oMygpt/ai-teaching-cases/issues/new?template=practice-note.yml) 发给我们。

---

## English summary

There are 66 copy-ready prompts in nine groups: lesson planning; questions and assessment; feedback; student-facing tutors; classroom activities; communication; PD and reflection; subject-specific; and inclusion and class work. A [prompt finder](browse.md) offers search and fill-in-the-blanks on the website. Each prompt states its source, the evidence behind it, and what to change before use.

**Five rules.**

1. Replace every [placeholder].
2. Give the AI your own materials, such as worked solutions and rubrics (ATC-003, ATC-007).
3. Student-facing prompts must say "no answers" (ATC-007).
4. Never enter student personal data or real exam questions (also required by China's 2025 guidance).
5. Teachers make the final call on facts, worked examples and judgements about students.

**Sources and licences.**

- [Source]: verbatim from published appendices.
- Mollick prompts: adapted from Lilach and Ethan Mollick's library; CC BY 4.0, with changes noted.
- Google LearnLM examples: Apache-2.0, with the English original included.
- [Curator-adapted]: written by the curators from the cases; CC BY 4.0.

The Harvard PS2 tutor prompt (ATC-003) is CC BY-NC-ND, so it is cited but not adapted. The World Bank Nigeria paper (ATC-008) describes its prompt principles but does not publish the prompts.
