---
id: P02
title_en: Guardrailed tutor — hints, not answers
translation_of: P02-guardrailed-tutor-hints-not-answers.md
evidence_strength: Strong
updated: 2026-12-23
---

# P02 Guardrailed tutor — hints, not answers

> 中文：[P02-guardrailed-tutor-hints-not-answers.md](P02-guardrailed-tutor-hints-not-answers.md)

## The problem

Given a general chatbot, the easiest thing for a student to do is ask for the answer. Practice scores look good, but the student has not learned. How do you make AI behave like a good tutor rather than doing the work?

## What to do

[Inference] Synthesised by the curators across several cases:

1. **State "give hints, never the final answer" in the prompt**, and ask it to move one small step at a time.
2. **Paste in your worked solution and common student errors.** This keeps the AI accurate and tells it where to nudge.
3. **Constrain the flow, not just the prompt.** Break multi-part problems into single steps, or use a platform that enforces the order. A long prompt alone cannot hold the sequence.
4. **Keep prompts short.** Too many rules get "diluted". Two or three example dialogues showing good guidance often work better than a list of rules.
5. **Add friction to answer-getting**: limit turns, block pasting whole problems or code.
6. **Re-test every time the model changes.** The same prompt can behave worse on a new model.

## Evidence

| Case | Design | Finding (from the original source) | Strength |
|---|---|---|---|
| [ATC-007](../cases/k12/007-tr-high-school-math-gpt-tutor-guardrails-rct.md) High-school maths, Türkiye | RCT, ~1,000 students | Unguarded GPT Base: practice +48%, but the AI-free exam was 17% below control. Guardrailed GPT Tutor (hints only, teacher solutions and common errors): practice +127%, exam no different from control | 5 |
| [ATC-003](../cases/higher-ed/003-us-harvard-ps2-ai-tutor-rct.md) Physics, Harvard | Crossover RCT | Prompts included teacher-written step-by-step solutions and the platform enforced part-by-part progress: learning gains more than double in-class active learning, effect size 0.73–1.3 SD. A system prompt alone could not reliably control multi-part problems | 5 |
| [ATC-012](../cases/higher-ed/012-nl-graduate-programming-llm-substitutive-use.md) Graduate programming, Netherlands | Quasi-experiment + lab experiments | Using AI to generate solutions was linked to lower scores on later exercises; asking for explanations deepened understanding; allowing copy-paste sharply increased solution requests | 4 |
| [ATC-006](../cases/lifelong/006-us-cs50-duck-ai-teaching-assistant.md) CS50 Duck, Harvard | Large-scale usage data | Despite instructions, 22% of replies contained code blocks; ~1,000-token prompts caused "instruction dilution"; GPT-4o produced more code; few-shot and fine-tuned versions were preferred by TAs | 2 |
| [ATC-002](../cases/k12/002-sg-northoaks-primary-sls-ai-assistants.md) Primary school, Singapore | Qualitative | Teachers capped student–AI interactions and set feedback to Socratic questioning or tiered hints | 0 |

## Limits and counter-examples

- [Source] Guardrails alone only prevented harm: in [ATC-007](../cases/k12/007-tr-high-school-math-gpt-tutor-guardrails-rct.md) GPT Tutor removed the negative effect but did not beat the control. Clear gains appeared in [ATC-003](../cases/higher-ed/003-us-harvard-ps2-ai-tutor-rct.md), which had a full pedagogical design, per-problem preparation and a dedicated platform.
- [Source] Preparation is costly: per-problem solutions and error lists are labour-intensive (ATC-007), and the ATC-003 platform took months.
- [Source] ATC-006 measured TA preferences, not student achievement.
- [Inference] Tasks without a single right answer (writing, open inquiry) need a different kind of guardrail, such as criteria and exemplars instead of answers. The collection has little evidence on this yet.

## Take-away resources

- [Guardrailed tutor prompt template](../toolkit/prompts/guardrailed-tutor.md)
- [Blind peer review loop for AI teaching assistants](../toolkit/process/ai-ta-review-loop.md)

## Open questions

- When do guardrailed tutors produce gains rather than just avoid harm? See [Open questions](open-questions.en.md) Q1.
- Are newer reasoning models better at following guardrails, or better at working around them?
