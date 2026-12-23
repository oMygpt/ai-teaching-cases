---
id: P04
title: AI 出初稿，教师做本土化与把关
title_en: AI drafts, the teacher localises and checks
summary: AI 能节省备课时间、让教案结构更完整，但创意、本地情境和关键数据的正确性仍要靠教师；最有效的分工是按环节使用 AI，再由教师改写与核查。
summary_en: AI can save planning time and produce more complete lesson structures, but creativity, local context and the correctness of key figures still depend on the teacher. The most effective split is to use AI phase by phase, then have the teacher rewrite and check.
cases: [ATC-001, ATC-017, ATC-015, ATC-014, ATC-016]
counter_cases: []
evidence_strength: 中等
stage_scope: [K12, 高校]
updated: 2026-12-23
---

# P04 AI 出初稿，教师做本土化与把关

> English: [P04-ai-drafts-teacher-localizes.en.md](P04-ai-drafts-teacher-localizes.en.md)

## 要解决的问题

用 AI 备课已经很普遍。它能省多少时间？质量会不会下降？哪些环节可以放心交给 AI，哪些必须自己来？

## 核心做法

【推论】以下是编者从多个案例归纳的做法：

1. **按环节拆开问**：不要一句“帮我写一份教案”，而是按导入、活动、解释、拓展、评价分别提问，每个环节最多迭代两三轮。
2. **先给依据**：把课程标准、已有的优质资源、学段和本地条件写进提示词。
3. **把 AI 用在它擅长的环节**：导入类比、活动点子发散、拓展任务、教案结构。
4. **教师必做三步**：把远方的、通用的例子换成学生身边的；逐一核对算例和数据是否前后一致；写清这节课学生何时能用 AI、用完怎么核查。
5. **保留“AI 原稿 + 教师批注”**：便于教研交流，也让“改了什么、为什么改”看得见。

## 证据

| 案例 | 设计 | 发现（均来自原始出处） | 证据强度 |
|---|---|---|---|
| [ATC-001](../cases/k12/001-uk-eef-aila-lesson-planning-rct.md) 英国 Aila | RCT，464 名教师 | 每周备课约 2.5 小时 vs 约 3 小时 19 分钟（约 −24%），质量评估未发现下降；职业早期和学科信心不足的教师更觉得有用 | 5 |
| [ATC-017](../cases/higher-ed/017-ph-preservice-filipino-lesson-plan-experiment.md) 菲律宾职前教师 | RCT，16 人 | ChatGPT 组教案组织和内容深度得分更高，创造力得分更低 | 3 |
| [ATC-015](../cases/higher-ed/015-kr-pusan-5e-earth-science-lesson-planning.md) 韩国职前教师 | 定性，8 人 | ChatGPT 在导入和拓展阶段最有帮助；探索活动与概念解释常常深度不够、与学段不匹配；默认给出远方例子，需要改写成学生身边的场景 | 0 |
| [ATC-014](../cases/k12/014-jp-nagaoka-llm-tts-lesson-video-system.md) 日本 AI 视频课 | 准实验，245 人 | 教师审核在交付前拦下了一个前后矛盾的 AI 算例 | 3 |
| [ATC-016](../cases/higher-ed/016-cn-music-teacher-education-genai-lesson-planning.md) 中国音乐师范生 | 单组前后测，59 人 | 12 份小组教案中“负责任 AI 使用护栏”得分最低（3.56/5），其次是情境适配度 | 1 |

## 适用边界与反例

- 【出处】证据最强的 [ATC-001](../cases/k12/001-uk-eef-aila-lesson-planning-rct.md) 只测了教师备课时间和资源质量，没有测学生学习结果；而且使用量在 10 周内持续下降，偏好改编已有教案的教师觉得用处不大。
- 【出处】其余研究样本小、多为职前教师，没有在真实课堂中检验教案效果。
- 【推论】对熟练教师，AI 的价值可能更多在“补充点子”而不是“从零生成”。

## 可以直接拿走的做法

- [按环节备课的提示词结构](../toolkit/prompts/phase-by-phase-lesson-planning.md)
- [AI 生成教学材料的交付前审核清单](../toolkit/checklists/ai-lesson-material-review.md)
- [AI 融合教案评价量规](../toolkit/rubrics/ai-integrated-lesson-plan-rubric.md)

## 开放问题

- 教师节省的时间，最终有没有转化为更好的课堂和学生学习？见 [开放问题汇总](open-questions.md) Q5。
- 新手教师借助 AI 备课，是在弥补经验不足，还是在跳过本该经历的专业成长？
