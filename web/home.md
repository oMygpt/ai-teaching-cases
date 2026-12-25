---
title: 首页
description: 经过原文核实的全球 AI 辅助教学案例、教学模式与教师工具包。负面结果照写，每条建议都能追溯到原文。
hide:
  - navigation
  - toc
  - footer
---

<!-- 网站首页模板（只用于网站）。链接写网站内路径；site: 开头的注释标记由 scripts/build_site.py 填充。 -->

# 全球 AI 辅助教学案例库

<div class="atc-hero" markdown>

真实课堂里的 AI 教学案例，每一个都**回到原文逐条核实**，用得好、用得不好的都写。读完一张卡只要两分钟，你会知道别人做了什么、效果如何、你可以怎么试、最大的坑在哪里。

<!-- site:stats -->

[English](en/index.md)

[提示词：66 条搜索即用](toolkit/prompt-library/browse.md){ .md-button .md-button--primary } [从这里开始](guides/start-here.md){ .md-button } [浏览全部案例](browse.md){ .md-button }

</div>

## 我想用 AI……

<div class="grid cards atc-home" markdown>

-   **第一次用 AI**

    ---

    按你的身份给一条阅读路径，30 分钟内能读完并试一次。

    [从这里开始](guides/start-here.md) · [进阶路线](guides/roadmap.md) · [常见问题](guides/faq.md)

-   **辅导学生，又不让他们抄答案**

    ---

    无护栏的 AI 让练习分上升、考试分下降；只给提示的“护栏导师”能避免这种下降。

    [P02 护栏导师](patterns/P02-guardrailed-tutor-hints-not-answers.md) · [提示词模板](toolkit/prompts/guardrailed-tutor.md) · [相关案例](topics/role-socratic-tutor.md)

-   **教学生把 AI 用对**

    ---

    只发链接没有用。教会学生三条“导师式”提示词，期末成绩提高 0.21 SD（ATC-018）。

    [P01 教会用法](patterns/P01-teach-usage-not-just-access.md) · [三封指导邮件](toolkit/student-guidance/uai-three-emails.md) · [AI 素养第一课](toolkit/lessons/ai-literacy-first-lesson.md)

-   **备课、出题更快**

    ---

    AI 备课可省下约四分之一时间（ATC-001），但例子、算例和使用边界要老师把关。

    [P04 AI 出初稿](patterns/P04-ai-drafts-teacher-localizes.md) · [分环节备课提示词](toolkit/prompts/phase-by-phase-lesson-planning.md) · [相关案例](topics/role-lesson-planning.md)

-   **做模拟练习**

    ---

    模拟病人、角色扮演：和 AI 对话之后，再按量表给反馈，才有明显提升。

    [P03 模拟加反馈](patterns/P03-simulation-plus-structured-feedback.md) · [提示词模板](toolkit/prompts/simulation-with-rubric-feedback.md) · [相关案例](topics/role-simulation.md)

-   **改作业和评价**

    ---

    用 AI 时的成绩不能说明学会了。哪些任务不用 AI、哪些任务放开用？

    [P05 撤掉 AI 再测一次](patterns/P05-test-without-ai.md) · [作业与评价改造指南](toolkit/assessment/assessment-redesign.md) · [课程 AI 使用说明](toolkit/policies/course-ai-use-statement.md)

-   **选一个合适的模型**

    ---

    主流模型在教学法选择题上都接近满分，排行榜已经分不出高下。要用你自己学生的错误去测。

    [模型评测](model-eval/README.md) · [30 分钟自测流程](model-eval/teacher-eval-protocol.md) · [在线评分表](model-eval/scoresheet.md) · [攻破你的 AI 助手](toolkit/prompt-library/07-pd-reflection.md)

-   **带同事、定学校规则**

    ---

    一套 60/90 分钟的教研工作坊，一份采购前的选型清单，一封给家长的信。

    [教研工作坊包](toolkit/pd/teacher-workshop-kit.md) · [选型清单](toolkit/checklists/choosing-an-ai-tool.md) · [家长信](toolkit/communication/parent-letter.md)

</div>

## 三个最重要的发现

1. **练习成绩上涨会骗人。** 土耳其一项高中数学实验中，用普通 AI 练习的学生练习分提高 48%，撤掉 AI 后的考试却比对照组低 17%。→ [P05](patterns/P05-test-without-ai.md)
2. **效果取决于怎么用，不取决于有没有。** 智利的计量经济学课只鼓励学生去用 AI，成绩没变；教会用法之后，期末成绩提高 0.21 SD。→ [P01](patterns/P01-teach-usage-not-just-access.md)
3. **只发工具，用的人会越来越少。** 泰国的药理学课 44.4% 的学生从未使用；英国的 AI 备课工具使用量在 10 周内持续下降。→ [避坑清单](pitfalls.md)

## 按学科找

<!-- site:subjects -->

也可以按 [学段和 AI 用途](topics/index.md) 或 [标签](tags.md) 找。

## 最新收录

<!-- site:latest -->

[全部案例 →](browse.md)

## 我们怎么保证可信

<div class="grid" markdown>

<div class="card" markdown>
**回到原文核实**：每个关键数字都标出原文页码。
</div>

<div class="card" markdown>
**出处和推论分开**：每条建议都标【出处】或【推论】。
</div>

<div class="card" markdown>
**负面结果照写**：没效果、有副作用的案例照样收录，见 [避坑清单](pitfalls.md)。
</div>

<div class="card" markdown>
**公开更正**：发现错误？[提交纠错](https://github.com/oMygpt/ai-teaching-cases/issues/new?template=correction.yml)。
</div>

</div>

详见 [怎么读懂证据](guides/reading-evidence.md) 和 [关于我们](docs/about.md)。

## 一起来做

本库最缺的是**普通老师在常规教学中的实践**，以及**非英语的原始资料**。

[分享你的实践](https://github.com/oMygpt/ai-teaching-cases/issues/new?template=practice-note.yml){ .md-button } [推荐一个案例](https://github.com/oMygpt/ai-teaching-cases/issues/new?template=case-lead.yml){ .md-button } [参与方式](CONTRIBUTING.md){ .md-button }
