# How to read the evidence

> [中文](reading-evidence.md) · Terms: [glossary](glossary.md)

When you read "AI raised scores by 30%", ask four questions.

## 1. What was measured?

| Measure | Tells you | Does not tell you |
|---|---|---|
| Satisfaction, "I feel I learned" | Whether students liked it | Whether they learned. ATC-019: 3.95/5 satisfaction, no difference in scores |
| Usage counts | Whether it was used | Whether it was used well. ATC-013: offering GPT-4 lowered overall course engagement |
| Scores **with** AI | What student + AI can do | What the student can do. ATC-007: practice +48% with AI, exam −17% without |
| Scores **without** AI | What the student learned | Retention, unless the test is delayed |
| Teacher time, rated work quality | Workload and output | Student learning |

Every case page has a **Tested without AI** row (Yes / No / N/A / Not disclosed). Read it first. See [P05](../patterns/P05-test-without-ai.en.md).

## 2. Compared with whom?

- **Randomised controlled trial:** the strongest evidence of cause.
- **Quasi-experiment:** a non-random comparison group. Check that the groups were similar to begin with.
- **No comparison:** before/after gains may just be a term's normal learning.
- **Self-selected users:** they may differ from non-users anyway (ATC-004).

## 3. Who ran it, and under what conditions?

- Was it delivered by a research team, or by an ordinary teacher in a regular class? Each card lists the implementer.
- Was the evaluation independent (ATC-001: EEF commissioned NFER)?
- How many students, and for how long? Treat studies with fewer than 30 participants or lasting only a week or two with caution.
- Which model was used? Cards record the model era, and results may change with newer models.

## 4. How big was the effect?

- Kraft (2020), drawing on 1,942 effect sizes from 747 RCTs, proposes benchmarks for causal studies of preK–12 interventions with student-achievement outcomes: **below 0.05 SD is small, 0.05 to under 0.20 medium, and 0.20 or more large**. They were built for schools, so use them only loosely for university courses ([*Educational Researcher*](https://doi.org/10.3102/0013189X20912798)).
- Short researcher-designed tests usually show larger effects than standardised exams. For example, ATC-003 reports 0.73–1.3 SD on a two-week topic test, while ATC-008 reports +0.21 SD on regular term exams.
- Check what a percentage is a percentage of: "practice scores +127%" and "pass rate +12 percentage points" are different kinds of number.
- The EEF Toolkit converts effect sizes to months of progress. We do not.

## Our evidence score (0–5)

The score is a transparent heuristic, not an official rating ([SCHEMA.md §5](../SCHEMA.md)):

- Design: RCT 3; quasi-experiment 2; large-scale usage data or a systematic course report 1; qualitative 0.
- +1 for a controlled design with an objective outcome.
- +1 if the analysed sample is 100 or more; −1 if it is under 30.

A high score means a more reliable design. It does not mean a better practice, or one that will work in your class. Qualitative cases (score 0) often explain *how* something was done and what was hard.

## Warning signs

- Only satisfaction or usage is reported.
- Only scores with AI are reported.
- The only evaluation is by the vendor.
- Users chose to use the tool and there is no comparison group.
- The sample is small or the study is short.
- No limitations are mentioned.

Every case card has a "pitfalls and limitations" section.

## Facts vs judgement

**[Source]** marks what the original says, with page locations. **[Inference]** marks the curators' judgement, which may be wrong. [Report a correction](https://github.com/oMygpt/ai-teaching-cases/issues/new?template=correction.yml).
