# 教学模式 Patterns

> English below.

**案例是证据，模式是启发。** 一个案例只说明“某个地方、某群人、某次做法的结果”；模式把多个案例放在一起，回答“哪种做法在不同地方反复出现效果、在哪里失效”。

每个模式页包含：要解决的问题、核心做法（编者归纳，标 `【推论】`）、证据表（每条都来自原始出处并链接到案例卡）、适用边界与反例、可以直接拿走的做法（链接到 [toolkit](../toolkit/README.md)）、开放问题。

| 编号 | 模式 | 证据强度 |
|---|---|---|
| [P01](P01-teach-usage-not-just-access.md) | 教会用法，而不只是给工具 | 中等 |
| [P02](P02-guardrailed-tutor-hints-not-answers.md) | 护栏导师：给提示，不给答案 | 较强 |
| [P03](P03-simulation-plus-structured-feedback.md) | AI 模拟练习要配上结构化反馈 | 初步 |
| [P04](P04-ai-drafts-teacher-localizes.md) | AI 出初稿，教师做本土化与把关 | 中等 |
| [P05](P05-test-without-ai.md) | 撤掉 AI 再测一次 | 较强 |
| [P06](P06-chat-logs-as-learning-data.md) | 把 AI 对话记录当作学情数据 | 初步 |

证据冲突与研究空白：[开放问题](open-questions.md)。

## 证据强度怎么定

- **较强**：至少 2 项对照研究（RCT 或准实验）方向一致，且至少 1 项在不用 AI 的条件下测了学习结果。
- **中等**：至少 1 项较强的对照研究，加上其他方向一致但较弱的证据。
- **初步**：只有小样本研究、单一学科，或主要是描述性证据。

## 新增或修改模式

1. 复制 [templates/pattern-template.md](../templates/pattern-template.md)，编号接续（P07…）。
2. 至少 2 个已收录案例支撑；证据表中的每句话都必须能在对应案例卡里找到。
3. 同时写英文版 `PNN-xxx.en.md`。
4. 运行 `python3 scripts/validate_cases.py --index`。

---

# Teaching patterns

**Cases are evidence; patterns are inspiration.** A case shows what happened in one place with one group. A pattern brings cases together to show which practices keep working across settings, and where they fail.

| ID | Pattern | Evidence |
|---|---|---|
| [P01](P01-teach-usage-not-just-access.en.md) | Teach how to use AI, not just give access | Moderate |
| [P02](P02-guardrailed-tutor-hints-not-answers.en.md) | Guardrailed tutor — hints, not answers | Strong |
| [P03](P03-simulation-plus-structured-feedback.en.md) | Pair AI simulations with rubric-based feedback | Emerging |
| [P04](P04-ai-drafts-teacher-localizes.en.md) | AI drafts, the teacher localises and checks | Moderate |
| [P05](P05-test-without-ai.en.md) | Test again without the AI | Strong |
| [P06](P06-chat-logs-as-learning-data.en.md) | Treat AI chat logs as learning data | Emerging |

Conflicts and gaps: [Open questions](open-questions.en.md).

**Strong**: at least two controlled studies (RCT or quasi-experiment) agree, and at least one measured learning without AI. **Moderate**: at least one strong controlled study plus consistent weaker evidence. **Emerging**: small samples, a single subject, or mainly descriptive evidence.
