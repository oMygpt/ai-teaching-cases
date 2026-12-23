# 角色模拟 + 量表反馈提示词模板

> 来自 [ATC-011](../../cases/higher-ed/011-de-munster-llm-patient-simulation-feedback-rct.md)、[ATC-010](../../cases/higher-ed/010-cn-anhui-medical-gpt-history-taking-rct.md) · 对应模式 [P03 AI 模拟练习要配上结构化反馈](../../patterns/P03-simulation-plus-structured-feedback.md)

## 原研究里有什么

【出处】ATC-011（明斯特大学）：两组学生与同一个 AI 病人对话，只有反馈组在每个病例后获得 AI 反馈，也只有反馈组成绩提升。

- 情境提示词与神经外科专家协商选定病例，经多轮试点调整病人的知识水平和对异常提问的反应。
- 反馈提示词嵌入 CRI-HTI 量表，要求 AI 按量表评估临床决策过程，并给出三条个性化改进建议，只针对决策过程，不传授医学知识。

【出处】ATC-010（安徽医科大学）：

- 定制 GPT 上传了教材章节和病历书写规范；系统指令规定病人的角色、沟通方式和回答边界，有意限制它主动提供过于直接或详尽的信息。
- 两名资深临床医生审核所有输出。
- 反馈按固定的四个维度：病史完整性、临床推理/逻辑、沟通、职业行为。

> **以下模板是【编者改编】**，不是原研究的提示词。建议把“角色”和“反馈”分成两段对话或两个助手，避免 AI 在扮演时跳出角色点评。

## 第一段：角色扮演

```text
你将扮演[角色，例如：一位 58 岁、因头痛三周来就诊的病人 / 一位对报价不满的客户 / 一位只会说西班牙语的旅店老板]。

【背景（学生看不到）】
[角色的完整设定：经历、关键信息、性格、情绪]

【规则】
1. 始终保持角色，不要跳出角色解释或给建议。
2. 只回答学生实际问到的内容；没被问到的关键信息不要主动说出。
3. 用[角色]会用的日常语言，不用专业术语。
4. 如果学生一次问好几个问题，只回答第一个，并说“您刚才问得有点多，一个一个来吧”。
5. 学生说“结束”时，回复“好的，谢谢”，然后停止。
```

## 第二段：按量表反馈

把整段对话记录和你的评分量表一起交给 AI：

```text
下面是一名学生与模拟[角色]的对话记录，以及本课程使用的评分量表。

【评分量表】
[粘贴你现有的量表：维度、每级描述]

【对话记录】
[粘贴记录]

请：
1. 按量表逐个维度给出等级，每个等级引用对话中的一句原话作为依据。
2. 给出恰好三条改进建议，每条都指向一个具体的做法（例如“在问用药史之前先确认症状出现的时间”）。
3. 只评价沟通和决策过程，不讲解学科知识。
4. 不要给总体评价或鼓励性的套话。
```

## English template

**Part 1 — role-play**

```text
You will play [role, e.g. a 58-year-old patient with three weeks of headaches / an unhappy client / an innkeeper who only speaks Spanish].

[BACKGROUND — hidden from the student]
[full persona: history, key facts, personality, mood]

[RULES]
1. Stay in character. Never step out to explain or advise.
2. Answer only what the student actually asks; do not volunteer key facts.
3. Use everyday language this person would use, not technical terms.
4. If the student asks several questions at once, answer only the first and say "One thing at a time, please."
5. When the student says "end", reply "OK, thank you" and stop.
```

**Part 2 — rubric feedback**

```text
Below is a transcript of a student talking with a simulated [role], and the rubric our course uses.

[RUBRIC]
[paste your rubric: dimensions and level descriptors]

[TRANSCRIPT]
[paste]

Please:
1. Rate each rubric dimension, quoting one line from the transcript as evidence for each rating.
2. Give exactly three improvement suggestions, each pointing to one concrete action.
3. Evaluate only the communication and decision process; do not teach subject content.
4. No overall praise or generic encouragement.
```

## 上线前

- [ ] 请一位有经验的同事先扮演学生试几轮，检查角色会不会主动“泄底”。
- [ ] 用同一份记录让 AI 反馈两次，看等级是否稳定；和你自己的评分对比一次。
- [ ] 反馈用的量表和你最终考核用的量表保持一致。

## 局限

- 【出处】两项研究都是医学、小样本、单中心、短期。
- 【出处】AI 角色没有表情、眼神和肢体语言；ATC-011 中有学生为了躲开响应延迟，把几个问题塞进一条消息，这在真实问诊中不现实。
- 【推论】AI 练习之后，最好再安排一次和真人的模拟或考核。
