# AI 生成教学材料交付前审核清单

> 来自 [ATC-014](../../cases/k12/014-jp-nagaoka-llm-tts-lesson-video-system.md)、[ATC-015](../../cases/higher-ed/015-kr-pusan-5e-earth-science-lesson-planning.md)、[ATC-016](../../cases/higher-ed/016-cn-music-teacher-education-genai-lesson-planning.md)、[ATC-017](../../cases/higher-ed/017-ph-preservice-filipino-lesson-plan-experiment.md) · 对应模式 [P04](../../patterns/P04-ai-drafts-teacher-localizes.md)

【出处】ATC-014（长冈技术科学大学）在 AI 生成幻灯片和讲稿后各设一道**强制性**的教师审核关卡，审核中发现并修正了一个自相矛盾的 AI 算例。ATC-016 把 GenAI 的局限归为四类：认识论（流畅但错误的学科解释）、审美、情境（超出学段或学校条件）和具身（无法替代教师示范）。

【编者改编】下面的清单按这四类局限组织，再加上 ATC-014 的算例核查。

## 审核清单

**1. 学科正确性（认识论）**
- [ ] 每个定义、公式、事实都对过教材或可靠来源。
- [ ] 每个算例从头算一遍，前后数字一致。（ATC-014）
- [ ] 图表的数据、单位、坐标轴和正文一致。
- [ ] 没有“听起来对但实际上错”的解释。

**2. 质量与风格（审美）**
- [ ] 例子、作品、文本的风格符合本学科的标准，不是“工整但平淡”。（ATC-017）
- [ ] 至少有一处是你自己的创意，而不是全部采用 AI 的方案。

**3. 情境适配**
- [ ] 难度和语言符合学段。（ATC-015）
- [ ] 例子换成了学生看得见、熟悉的场景。（ATC-015）
- [ ] 需要的器材、时间、场地学校都有。（ATC-016）
- [ ] 适合班里不同水平的学生。

**4. 教师角色（具身）**
- [ ] 需要示范、演示、现场判断的部分由教师完成，没有交给 AI。（ATC-016）

**5. AI 使用边界**
- [ ] 写清了学生在哪一步可以用 AI、哪一步不能用。（ATC-016）
- [ ] 写清了学生用 AI 后怎么核查。
- [ ] 学生提交的材料里说明了哪些部分用了 AI。

**6. 视频或音频材料（如适用）**
- [ ] 完整试听一遍。（ATC-014）
- [ ] 跨页没有重复的口播内容。（ATC-014 的“跨页听觉去重”标准）
- [ ] 每页只讲一个核心信息。（ATC-014）

---

## English version

ATC-014 placed mandatory teacher review gates after AI-generated slides and after AI-generated scripts, and caught a self-contradictory worked example. ATC-016 groups GenAI's limits into four types: epistemic, aesthetic, contextual and embodied. The checklist follows those four.

1. **Correctness**: check every definition, formula and fact against a reliable source; recompute every worked example (ATC-014); check charts against the text; watch for fluent but wrong explanations.
2. **Quality**: does it meet your subject's standards rather than being "tidy but bland" (ATC-017)? Include at least one idea of your own.
3. **Context**: right level and language for the grade (ATC-015); local, visible examples (ATC-015); equipment, time and space you actually have (ATC-016); works for mixed abilities.
4. **Teacher's role**: demonstrations and live judgement stay with the teacher (ATC-016).
5. **AI-use boundary**: say when students may use AI and how they check it (ATC-016); students declare AI use.
6. **Audio/video**: listen all the way through, remove repetition across slides, one core message per slide (ATC-014).
