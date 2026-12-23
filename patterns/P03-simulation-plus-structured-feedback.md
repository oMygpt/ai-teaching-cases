---
id: P03
title: AI 模拟练习要配上结构化反馈
title_en: Pair AI simulations with rubric-based feedback
summary: 让 AI 扮演病人等角色供学生练习时，每轮结束后按评分量表给出具体反馈，是看到学习收益的关键；只对话、不反馈，收益不明显。
summary_en: When AI plays a role (such as a patient) for students to practise with, rubric-based feedback after each round is what produced learning gains. Conversation without feedback showed no clear benefit.
cases: [ATC-011, ATC-010]
counter_cases: []
evidence_strength: 初步
stage_scope: [高校]
updated: 2026-12-23
---

# P03 AI 模拟练习要配上结构化反馈

> English: [P03-simulation-plus-structured-feedback.en.md](P03-simulation-plus-structured-feedback.en.md)

## 要解决的问题

问诊、谈判、口语对话这类技能需要大量练习，但真人扮演者（教师、标准化病人）时间有限、成本高。AI 可以扮演对话对象，随时陪练。问题是：光和 AI 练对话，够不够？

## 核心做法

【推论】以下是编者从两个医学案例归纳的做法：

1. **情景提示词请专家把关**：写清角色背景、性格和“不主动透露信息”等规则，先由资深同事试玩纠错。
2. **每轮结束后加一个反馈步骤**：让 AI 按课程已有的评分量表打分，并给出两三条具体改进建议。
3. **AI 反馈和教师评分用同一份量表**，学生能清楚看到差距在哪里。
4. **和真人练习搭配**：先用 AI 反复练，再上真人模拟或考核。

## 证据

| 案例 | 设计 | 发现（均来自原始出处） | 证据强度 |
|---|---|---|---|
| [ATC-011](../cases/higher-ed/011-de-munster-llm-patient-simulation-feedback-rct.md) 德国明斯特医学 | RCT，21 人 | 两组都与同一个 AI 模拟病人对话，只有反馈组在每个病例后获得按 CRI-HTI 量表生成的三条改进建议：反馈组 3.60 vs 无反馈组 3.02（偏 η² = 0.198），无反馈组反而从基线下降 | 3 |
| [ATC-010](../cases/higher-ed/010-cn-anhui-medical-gpt-history-taking-rct.md) 安徽医科大学 | RCT，56 人 | 定制 GPT 病人 + 四维度自动反馈，对照为教师扮演病人 + 同一框架反馈：结构化临床考核 86.79 vs 73.64（Cohen's d = 2.57） | 4 |

## 适用边界与反例

- 【出处】两项研究样本都很小、都在医学领域、都是短期训练。
- 【出处】AI 病人没有表情、眼神、手势等非语言线索；[ATC-010](../cases/higher-ed/010-cn-anhui-medical-gpt-history-taking-rct.md) 的作者认为这可能放大了 AI 组相对真人模拟的优势。
- 【出处】[ATC-011](../cases/higher-ed/011-de-munster-llm-patient-simulation-feedback-rct.md) 中部分学生为了绕过响应延迟，把多个问题塞进一条消息，这在真实问诊中并不现实；它的效果用聊天记录评分，没有在真人场景中测。
- 【推论】这个模式可能也适用于外语口语、谈判、客户沟通、课堂管理模拟等领域，但案例库里还没有这些领域的证据。

## 可以直接拿走的做法

- [角色模拟 + 量表反馈提示词模板](../toolkit/prompts/simulation-with-rubric-feedback.md)

## 开放问题

- 在 AI 上练出来的技能，能否迁移到真人场景？见 [开放问题汇总](open-questions.md) Q6。
- 反馈由 AI 生成和由教师生成，效果差多少？
