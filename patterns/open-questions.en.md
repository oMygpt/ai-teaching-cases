# Open questions: conflicting evidence and gaps

> 中文：[open-questions.md](open-questions.md)

This page lists where cases **disagree** or where **evidence is missing**. These are the most valuable places for new cases and new research. Suggest studies or practice that could answer them via [Issues](https://github.com/oMygpt/ai-teaching-cases/issues).

_Last updated: 2026-12-23 (based on 19 cases)_

## Q1 When do guardrailed tutors produce gains rather than just avoid harm?

- [Source] [ATC-007](../cases/k12/007-tr-high-school-math-gpt-tutor-guardrails-rct.md): a guardrailed GPT Tutor removed the exam penalty caused by unguarded AI but did not beat the control.
- [Source] [ATC-003](../cases/higher-ed/003-us-harvard-ps2-ai-tutor-rct.md): a tutor designed on pedagogical principles, with per-problem solutions and platform-enforced steps, more than doubled learning gains over in-class active learning.
- [Inference] The difference may lie in design completeness, stage (high school vs university), content, or the comparison condition (self-study vs active learning). We cannot tell yet.

## Q2 Does offering AI raise or lower engagement?

- [Source] [ATC-013](../cases/lifelong/013-global-stanford-code-in-place-gpt4-rct.md): offering GPT-4 cut exam participation by 4.3 points. [ATC-019](../cases/higher-ed/019-th-sut-pharmacology-voluntary-chatbot-quasi-exp.md): the control group showed higher behavioural engagement.
- [Source] [ATC-003](../cases/higher-ed/003-us-harvard-ps2-ai-tutor-rct.md): AI-group students reported higher engagement and motivation. [ATC-008](../cases/k12/008-ng-edo-ai-afterschool-english-rct.md): more attendance meant higher scores.
- [Inference] It may depend on whether AI is an optional extra or part of the course itself; see [P01](P01-teach-usage-not-just-access.en.md).

## Q3 Who benefits more — does AI widen or narrow gaps?

- [Source] [ATC-012](../cases/higher-ed/012-nl-graduate-programming-llm-substitutive-use.md): AI helped students with more prior knowledge and hurt those with less.
- [Source] [ATC-008](../cases/k12/008-ng-edo-ai-afterschool-english-rct.md): higher-baseline and higher-SES students gained more, girls gained more, and effects were positive across the ability distribution.
- [Source] [ATC-013](../cases/lifelong/013-global-stanford-code-in-place-gpt4-rct.md): exam participation rose 14.8 points among learners from lower-HDI countries.
- [Inference] The direction is inconsistent and may depend on teacher guidance and learners' context. This is one of the biggest gaps in the collection.

## Q4 How long does learning last?

- [Source] Almost all cases measured only short-term outcomes; ATC-007, ATC-010 and ATC-011 explicitly list long-term effects as a limitation.
- Needed: delayed tests and cross-semester follow-up.

## Q5 Does teachers' time saved turn into better teaching?

- [Source] [ATC-001](../cases/k12/001-uk-eef-aila-lesson-planning-rct.md): AI planning saved about 24% of time without loss of quality, but student learning was not measured. EEF also lists whether AI plans compensate for novice teachers' inexperience, or lower lesson quality, as an open question.
- Needed: studies that measure both teacher workload and student learning.

## Q6 Do skills practised with AI transfer to real people?

- [Source] ATC-010 and ATC-011: AI patients lack non-verbal cues, and some students developed unrealistic questioning strategies.
- Needed: assessment in human simulations or real clinical settings after AI practice, and evidence beyond medicine (spoken language, negotiation, classroom management).

## Q7 Do findings hold for newer models?

- [Source] Of 19 cases, 2 used early chat models (GPT-3.5), 9 used GPT-4-class models, only 1 explicitly used a 2025-or-later model (ATC-019), and 7 did not disclose the model. ATC-006 found that switching models changed the AI's teaching behaviour.
- [Inference] Changes in model capability may date findings about guardrails or AI errors, so cases need periodic revisits (see [docs/review-process.md](../docs/review-process.md)).

## Q8 Do effects survive when ordinary teachers implement them?

- [Source] Only 4 of 19 cases were implemented by classroom teachers in regular teaching (ATC-001, 002, 004, 008); the rest were mainly designed or led by research teams.
- Needed: more cases of ordinary teachers in ordinary classrooms without research support. This is exactly where teacher submissions can help; see [Practice Notes](../practice-notes/README.md).
