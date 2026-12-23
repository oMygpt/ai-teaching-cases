---
id: P03
title_en: Pair AI simulations with rubric-based feedback
translation_of: P03-simulation-plus-structured-feedback.md
evidence_strength: Emerging
updated: 2026-12-23
---

# P03 Pair AI simulations with rubric-based feedback

> 中文：[P03-simulation-plus-structured-feedback.md](P03-simulation-plus-structured-feedback.md)

## The problem

Skills such as history-taking, negotiation or spoken conversation need lots of practice, but human role-players are scarce and expensive. AI can play the other person at any time. Is conversation practice with AI enough?

## What to do

[Inference] Synthesised by the curators from two medical cases:

1. **Have an expert check the scenario prompt.** Specify the role's background, personality and rules such as "don't volunteer information", and let a senior colleague test it first.
2. **Add a feedback step after every round.** Have the AI score the student against your existing rubric and give two or three concrete suggestions.
3. **Use the same rubric for AI feedback and teacher grading**, so students see exactly where the gap is.
4. **Combine with human practice**: rehearse repeatedly with AI, then move to a human simulation or assessment.

## Evidence

| Case | Design | Finding (from the original source) | Strength |
|---|---|---|---|
| [ATC-011](../cases/higher-ed/011-de-munster-llm-patient-simulation-feedback-rct.md) Medicine, Münster | RCT, 21 students | Both groups talked to the same AI patient; only the feedback group got three suggestions per case based on the CRI-HTI rubric. Feedback 3.60 vs no feedback 3.02 (partial η² = 0.198); the no-feedback group fell below its baseline | 3 |
| [ATC-010](../cases/higher-ed/010-cn-anhui-medical-gpt-history-taking-rct.md) Medicine, Anhui | RCT, 56 students | Custom GPT patient with automatic four-dimension feedback vs teacher role-play with feedback on the same framework: structured clinical exam 86.79 vs 73.64 (Cohen's d = 2.57) | 4 |

## Limits and counter-examples

- [Source] Both studies are small, single-site, short-term and in medicine.
- [Source] AI patients lack facial expressions, eye contact and gestures; the ATC-010 authors think this may have inflated the AI group's advantage.
- [Source] In ATC-011 some students packed several questions into one message to avoid response lag, which is unrealistic, and outcomes were scored from chat transcripts rather than human encounters.
- [Inference] The pattern may transfer to spoken language, negotiation, customer communication or classroom-management simulations, but the collection has no evidence from those fields yet.

## Take-away resources

- [Role simulation with rubric feedback prompt template](../toolkit/prompts/simulation-with-rubric-feedback.md)

## Open questions

- Do skills practised with AI transfer to real people? See [Open questions](open-questions.en.md) Q6.
- How much difference does it make whether feedback comes from the AI or a teacher?
