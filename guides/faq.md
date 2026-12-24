# 常见问题 FAQ

> English version at the end.

**这些案例能直接照搬到我的课上吗？**
不能直接照搬，但可以借鉴。原研究的效果来自整套设计：时机、教师在场、评价方式、学生基础。先在一个班小范围试，并安排一次不用 AI 的检查（[P05](../patterns/P05-test-without-ai.md)）。每张卡的“我可以怎么试”都标了【推论】，是编者的建议，不是原研究的结论。

**证据强度分是官方评级吗？**
不是。这是编者按公开规则算的启发式分数，方便快速比较，见 [怎么读懂证据](reading-evidence.md)。

**为什么要收负面和无差异的结果？**
因为老师最需要知道的，往往是“什么情况下不管用”。19 个案例中有 6 个是负向、无差异或混合结果，例如 ATC-019 中 44.4% 的学生从未使用。汇总见 [避坑清单](https://omygpt.github.io/ai-teaching-cases/pitfalls.html)。

**我们学校没有经费买 AI 工具，有能用的吗？**
有。在 [案例浏览](https://omygpt.github.io/ai-teaching-cases/browse.html) 里把“成本”选成“免费工具即可复现”，目前有 9 个案例。ATC-008 用的是免费的 Microsoft Copilot，ATC-018 用的是免费 ChatGPT 里的课程定制 GPT。

**学生年龄小，能用 AI 吗？**
先看学校和当地的规定，以及工具的用户协议。据[联合国新闻](https://news.un.org/en/story/2023/09/1140477)报道，联合国教科文组织 2023 年的指南建议各国政府“考虑”为课堂使用生成式 AI 设定 13 岁的年龄限制。这是建议各国考虑的做法，不是统一规定。在中国，教育部基础教育教学指导委员会《中小学生成式人工智能使用指南（2025 年版）》规定：小学阶段禁止学生独自使用开放式内容生成功能，教师可在课内适当使用辅助教学；初中可适度探索生成内容的逻辑性分析；高中允许结合技术原理开展探究性学习。低年级可以由老师操作、全班一起看，学生不用自己的账号，见 [AI 素养第一课](../toolkit/lessons/ai-literacy-first-lesson.md) 和 [给家长的一封信](../toolkit/communication/parent-letter.md)。

**用 AI 会不会让学生偷懒、学不会？**
可能会，要看怎么用。ATC-007 中直接用普通 AI 的学生，撤掉 AI 后考试成绩更低；加了“只给提示”的护栏后，这种下降基本消失。见 [P02 护栏导师](../patterns/P02-guardrailed-tutor-hints-not-answers.md) 和 [作业与评价改造指南](../toolkit/assessment/assessment-redesign.md)。

**为什么原始资料几乎都是英文？**
这是我们最想补上的缺口之一。如果你知道中文、西班牙语、日语等语言发表的真实案例，请 [推荐线索](https://github.com/oMygpt/ai-teaching-cases/issues/new?template=case-lead.yml)。

**我可以把这里的内容用在培训、讲座或教材里吗？**
可以。本库自写的文字按 [CC BY 4.0](https://github.com/oMygpt/ai-teaching-cases/blob/main/LICENSE) 发布，注明来源即可，引用格式见每张案例卡底部。论文原文的引用部分（标【原文】），版权仍属原作者。

**怎么推荐案例、分享自己的实践、指出错误？**
见 [参与贡献](../CONTRIBUTING.md)。目前通过 GitHub 表单提交（需要免费的 GitHub 账号）；不需要账号的 [在线表单](../docs/submission-form.md) 正在准备中。GitHub 表单：[推荐线索](https://github.com/oMygpt/ai-teaching-cases/issues/new?template=case-lead.yml)、[实践笔记](https://github.com/oMygpt/ai-teaching-cases/issues/new?template=practice-note.yml)、[纠错](https://github.com/oMygpt/ai-teaching-cases/issues/new?template=correction.yml)。

**多久更新一次？**
目标是每周新增 2–4 个案例，每月一期 [通讯](../newsletter/README.md)，每半年一份 [证据报告](../reports/README.md)。每次更新的内容见 [更新记录](../CHANGELOG.md)。

**谁在维护？有没有商业利益？**
见 [关于我们](../docs/about.md)。

---

## English

- **Can I copy a case directly?** No. Adapt it instead. Results depend on the whole design, so pilot in one class and include an AI-free check (P05). "Try it yourself" suggestions are curator inferences.
- **Is the evidence score official?** No. It is a transparent heuristic; see [How to read the evidence](reading-evidence.en.md).
- **Why include negative results?** Knowing when something fails matters most. Six of the 19 cases are negative, null or mixed.
- **No budget?** Filter the browser for "Free tools are enough". Nine cases qualify, for example ATC-008 (free Copilot) and ATC-018 (a custom GPT on free ChatGPT).
- **Young students?** Follow local rules and the tool's terms. UNESCO's 2023 guidance asks governments to *consider* an age limit of 13 for classroom use of generative AI (UN News); it is not a binding rule. With younger pupils, the teacher operates the tool on a shared screen.
- **Will AI make students lazy?** It can. Unguarded AI lowered AI-free exam scores in ATC-007, and guardrails removed that drop. See P02 and the assessment redesign guide.
- **Why mostly English sources?** It is a gap we want to close. Please suggest non-English cases.
- **Can I reuse the content?** Yes, under CC BY 4.0 with attribution. Quoted source material stays under its original copyright.
- **How to contribute?** See [CONTRIBUTING](../CONTRIBUTING.md). Submissions currently go through GitHub issue forms; an online form that needs no account is being set up.
- **How often is it updated?** The aim is 2–4 new cases a week, a monthly newsletter and a twice-yearly evidence report. See the [changelog](../CHANGELOG.md).
- **Who runs it?** See [About](../docs/about.md).
