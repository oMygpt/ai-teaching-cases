# 开放问题：证据冲突与研究空白

> English: [open-questions.en.md](open-questions.en.md)

这一页列出案例之间**结论不一致**或**还没有证据**的地方。它们是最值得补充新案例、也最值得研究者去做的方向。每个问题都写明目前有哪些案例相关。欢迎通过 [Issue](https://github.com/oMygpt/ai-teaching-cases/issues) 推荐能回答这些问题的研究或实践。

_最近更新：2026-12-23（基于 19 个案例）_

## Q1 护栏导师什么时候能带来收益，而不只是避免伤害？

- 【出处】[ATC-007](../cases/k12/007-tr-high-school-math-gpt-tutor-guardrails-rct.md)：加了护栏的 GPT Tutor 消除了无护栏 AI 造成的考试下降，但没有超过对照组。
- 【出处】[ATC-003](../cases/higher-ed/003-us-harvard-ps2-ai-tutor-rct.md)：按教学原则设计、逐题准备分步解答、由平台强制推进的 AI 导师，学习增益是课堂主动学习的两倍多。
- 【推论】差别可能来自教学设计的完整程度、学段（高中 vs 大学）、学科内容或对照条件（自习 vs 课堂主动学习），目前无法区分。

## Q2 提供 AI 会提高还是降低学习投入？

- 【出处】[ATC-013](../cases/lifelong/013-global-stanford-code-in-place-gpt4-rct.md)：开放 GPT-4 后考试参与下降 4.3 个百分点；[ATC-019](../cases/higher-ed/019-th-sut-pharmacology-voluntary-chatbot-quasi-exp.md)：对照组的行为投入反而更高。
- 【出处】[ATC-003](../cases/higher-ed/003-us-harvard-ps2-ai-tutor-rct.md)：AI 组自评的投入度和动机更高；[ATC-008](../cases/k12/008-ng-edo-ai-afterschool-english-rct.md)：出勤越多成绩越高。
- 【推论】投入的变化可能取决于 AI 是“额外开放的工具”还是“课程本身的一部分”，见模式 [P01](P01-teach-usage-not-just-access.md)。

## Q3 谁受益更多：AI 会扩大还是缩小差距？

- 【出处】[ATC-012](../cases/higher-ed/012-nl-graduate-programming-llm-substitutive-use.md)：AI 帮助先前知识较多的学生，损害先前知识较少的学生。
- 【出处】[ATC-008](../cases/k12/008-ng-edo-ai-afterschool-english-rct.md)：基线成绩和社会经济地位较高的学生获益更多，女生获益更大，但整个能力分布上都有正向效果。
- 【出处】[ATC-013](../cases/lifelong/013-global-stanford-code-in-place-gpt4-rct.md)：来自人类发展指数较低国家的学生，参加考试的比例上升 14.8 个百分点。
- 【推论】结果方向不一致，可能与有没有教师引导、学习者所处环境有关。这是案例库最需要补充的方向之一。

## Q4 学到的东西能保持多久？

- 【出处】几乎所有案例都只测了干预结束时的短期结果；[ATC-007](../cases/k12/007-tr-high-school-math-gpt-tutor-guardrails-rct.md)、[ATC-010](../cases/higher-ed/010-cn-anhui-medical-gpt-history-taking-rct.md)、[ATC-011](../cases/higher-ed/011-de-munster-llm-patient-simulation-feedback-rct.md) 都明确把长期效果列为局限。
- 需要：延迟测验、跨学期追踪的研究。

## Q5 教师节省的时间，有没有转化为更好的教学？

- 【出处】[ATC-001](../cases/k12/001-uk-eef-aila-lesson-planning-rct.md)：AI 备课节省约 24% 的时间，质量未下降，但没有测学生学习结果；EEF 也把“新手教师借助 AI 教案是弥补经验不足还是降低课的质量”列为开放问题。
- 需要：同时测量教师工作量和学生学习结果的研究。

## Q6 在 AI 上练出的技能，能迁移到真人场景吗？

- 【出处】[ATC-010](../cases/higher-ed/010-cn-anhui-medical-gpt-history-taking-rct.md)、[ATC-011](../cases/higher-ed/011-de-munster-llm-patient-simulation-feedback-rct.md)：AI 模拟病人缺少非语言线索，部分学生发展出不符合真实场景的提问策略。
- 需要：AI 练习后在真人模拟或真实临床中考核的研究，以及医学以外领域（口语、谈判、课堂管理）的证据。

## Q7 结论在新一代模型上还成立吗？

- 【出处】19 个案例中，有 2 个使用早期聊天模型（GPT-3.5），9 个使用 GPT-4 级模型，只有 1 个明确使用 2025 年以后的模型（[ATC-019](../cases/higher-ed/019-th-sut-pharmacology-voluntary-chatbot-quasi-exp.md)），另外 7 个未披露模型。[ATC-006](../cases/lifelong/006-us-cs50-duck-ai-teaching-assistant.md) 发现换模型会改变 AI 的教学行为。
- 【推论】模型能力的变化可能让“护栏是否有效”“AI 是否出错”等结论过时，案例需要定期回访（见 [docs/review-process.md](../docs/review-process.md)）。

## Q8 由普通任课教师实施时，效果还在吗？

- 【出处】19 个案例中，只有 4 个由任课教师在常规教学中实施（ATC-001、002、004、008），其余主要由研究团队设计或主导。
- 需要：更多“普通老师、普通课堂、无研究团队支持”的案例。这也是一线教师投稿最能补位的地方，见 [实践笔记](../practice-notes/README.md)。
