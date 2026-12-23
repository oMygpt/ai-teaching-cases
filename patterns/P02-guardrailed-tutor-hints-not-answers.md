---
id: P02
title: 护栏导师：给提示，不给答案
title_en: Guardrailed tutor — hints, not answers
summary: 不加约束的聊天 AI 会被学生当作“答案机”，短期表现上升、独立表现下降；给 AI 加上“只给提示”的规则、标准解答和流程约束，至少能止损，配合完整的教学设计才看到明显收益。
summary_en: Unconstrained chat AI gets used as an answer machine, raising short-term performance but lowering independent performance. Guardrails (hints only, reference solutions, enforced steps) at least prevent the harm, and clear gains appeared only alongside a full pedagogical design.
cases: [ATC-007, ATC-003, ATC-012, ATC-006, ATC-002]
counter_cases: []
evidence_strength: 较强
stage_scope: [K12, 高校, 终身学习]
updated: 2026-12-23
---

# P02 护栏导师：给提示，不给答案

> English: [P02-guardrailed-tutor-hints-not-answers.en.md](P02-guardrailed-tutor-hints-not-answers.en.md)

## 要解决的问题

学生拿到通用聊天 AI 后，最省力的用法是直接问“答案是什么”。这会让练习成绩好看，但学生自己并没有学会。怎样设计 AI，才能让它像好的导师那样引导，而不是代劳？

## 核心做法

【推论】以下是编者从多个案例归纳的做法：

1. **在提示词里写明“只给提示、不给最终答案”**，并要求它每次只推进一小步。
2. **把教师写好的标准解答和学生常见错误贴进提示词**：既防止 AI 算错，也让它知道该在哪里提醒。
3. **用流程而不只是提示词来约束**：把多步骤题拆成单步，或用平台强制按顺序推进；只靠一段长提示词管不住。
4. **提示词宁短勿长**：规则太多会被“稀释”，用两三段示范对话展示“好的引导”往往比堆规则有效。
5. **给“代答”加一点摩擦**：限制对话轮数、禁止粘贴整段代码或题目。
6. **每次换模型都重测一遍**：同样的提示词在新模型上可能表现更差。

## 证据

| 案例 | 设计 | 发现（均来自原始出处） | 证据强度 |
|---|---|---|---|
| [ATC-007](../cases/k12/007-tr-high-school-math-gpt-tutor-guardrails-rct.md) 土耳其高中数学 | RCT，近 1,000 人 | 无护栏的 GPT Base：练习 +48%，撤掉 AI 后考试比对照组低 17%。加护栏（只给提示 + 教师解答与常见错误）的 GPT Tutor：练习 +127%，考试与对照组无差异 | 5 |
| [ATC-003](../cases/higher-ed/003-us-harvard-ps2-ai-tutor-rct.md) 哈佛物理 | 交叉 RCT | 提示词含教师预写的分步解答、平台强制逐部分推进：学习增益是课堂主动学习的两倍多，效应量 0.73–1.3 SD；作者发现单靠系统提示词无法可靠控制多步骤题 | 5 |
| [ATC-012](../cases/higher-ed/012-nl-graduate-programming-llm-substitutive-use.md) 荷兰研究生编程 | 准实验 + 实验室实验 | 让 AI 生成解答替代练习，与后续题目成绩下降相关；请 AI 讲解的学生理解更深；允许复制粘贴会显著增加索要解答 | 4 |
| [ATC-006](../cases/lifelong/006-us-cs50-duck-ai-teaching-assistant.md) 哈佛 CS50 Duck | 大规模运行数据 | 即使指令要求不给答案，22% 的回复仍含代码块；系统提示词近 1,000 token 时出现“指令稀释”；换用 GPT-4o 后代码块增多；少样本示例和微调版更受助教偏好 | 2 |
| [ATC-002](../cases/k12/002-sg-northoaks-primary-sls-ai-assistants.md) 新加坡小学 | 定性 | 教师限制学生与 AI 的互动次数，把反馈设为苏格拉底式提问或分层提示 | 0 |

## 适用边界与反例

- 【出处】护栏本身只起止损作用：[ATC-007](../cases/k12/007-tr-high-school-math-gpt-tutor-guardrails-rct.md) 的 GPT Tutor 消除了负面影响，但没有带来超过对照组的学习收益。明显的正向收益出现在 [ATC-003](../cases/higher-ed/003-us-harvard-ps2-ai-tutor-rct.md)，那里有完整的教学设计、逐题准备和专门平台。
- 【出处】准备成本高：[ATC-007](../cases/k12/007-tr-high-school-math-gpt-tutor-guardrails-rct.md) 称逐题编写解答和常见错误是劳动密集型工作，[ATC-003](../cases/higher-ed/003-us-harvard-ps2-ai-tutor-rct.md) 的平台开发用了几个月。
- 【出处】[ATC-006](../cases/lifelong/006-us-cs50-duck-ai-teaching-assistant.md) 的改进以助教偏好衡量，没有学生成绩数据。
- 【推论】写作、开放探究等没有“标准解答”的任务，护栏要换一种写法（如给标准与范例而不是答案），目前案例库里缺少这类证据。

## 可以直接拿走的做法

- [护栏导师提示词模板](../toolkit/prompts/guardrailed-tutor.md)
- [AI 助教质量的同行盲评流程](../toolkit/process/ai-ta-review-loop.md)

## 开放问题

- 护栏导师在什么条件下能“带来收益”而不只是“避免伤害”？见 [开放问题汇总](open-questions.md) Q1。
- 新一代推理模型是否更守规矩，还是更擅长“绕过护栏给答案”？
