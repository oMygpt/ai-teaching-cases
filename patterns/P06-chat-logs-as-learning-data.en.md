---
id: P06
title_en: Treat AI chat logs as learning data
translation_of: P06-chat-logs-as-learning-data.md
evidence_strength: Emerging
updated: 2026-12-23
---

# P06 Treat AI chat logs as learning data

> 中文：[P06-chat-logs-as-learning-data.md](P06-chat-logs-as-learning-data.md)

## The problem

Student–AI conversations are a new kind of data: when students asked, what they asked and how. What can teachers learn from them, and how can they use them without overstepping?

## What to do

[Inference] Synthesised by the curators across several cases:

1. **Sample a batch of conversations every week** (say 20), group students' sticking points by topic, and address them next lesson.
2. **Watch the share of "just give me the answer" messages**, an early sign the AI is being used as an answer machine.
3. **Use usage logs to judge whether the tool is used at all**, not just surveys.
4. **Tell students in advance** who will read the logs, for what purpose, and how data are stored. Respect privacy concerns.

## Evidence

| Case | Design | Finding (from the original source) | Strength |
|---|---|---|---|
| [ATC-004](../cases/higher-ed/004-au-sydney-biology-cogniti-agents.md) Biology, Sydney | Course report | Teachers analysed conversations, found students mostly sought help with academic writing, assessment preparation, applying concepts and integrating evidence, and adjusted teaching; some students worried about privacy | 2 |
| [ATC-006](../cases/lifelong/006-us-cs50-duck-ai-teaching-assistant.md) CS50, Harvard | Large-scale usage data | Analysing 10 million messages showed 22% of replies contained code blocks and "here's an example" phrasing appeared about 1.9 million times, prompting prompt redesign | 2 |
| [ATC-009](../cases/higher-ed/009-cn-tsinghua-maic-multi-agent-classroom.md) MAIC, Tsinghua | Course report | The number and length of in-class chat messages correlated with quiz scores, even after controlling for earlier scores | 2 |
| [ATC-019](../cases/higher-ed/019-th-sut-pharmacology-voluntary-chatbot-quasi-exp.md) Pharmacology, Thailand | Cluster quasi-experiment | Logs showed 44.4% never used the bot, while survey satisfaction was 3.95/5 | 3 |
| [ATC-007](../cases/k12/007-tr-high-school-math-gpt-tutor-guardrails-rct.md) High-school maths, Türkiye | RCT | Message analysis showed unguarded-group students most often asked for answers outright; guardrailed-group students increasingly asked for help or attempted answers | 5 |
| [ATC-002](../cases/k12/002-sg-northoaks-primary-sls-ai-assistants.md) Primary school, Singapore | Qualitative | Teachers can view student–assistant chat logs on the platform | 0 |

## Limits

- [Source] These cases show that logs reveal problems. None tested whether teachers reading logs and adjusting teaching improves learning. The strength column rates each study overall, not this practice.
- [Source] Student concerns in ATC-004 are a reminder that logs raise privacy issues that need transparent handling.
- [Inference] With minors, follow school and local data-protection rules, and prefer aggregate analysis.

## Take-away resources

- [Weekly chat-log review routine](../toolkit/process/chat-log-review-routine.md)
- [Blind peer review loop for AI teaching assistants](../toolkit/process/ai-ta-review-loop.md)

## Open questions

- How much does teaching adjusted from chat logs improve learning?
- Do students ask differently once they know teachers can read their chats?
