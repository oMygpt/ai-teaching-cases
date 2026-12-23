# 分环节备课提示词结构

> 来自 [ATC-016](../../cases/higher-ed/016-cn-music-teacher-education-genai-lesson-planning.md)、[ATC-015](../../cases/higher-ed/015-kr-pusan-5e-earth-science-lesson-planning.md)、[ATC-001](../../cases/k12/001-uk-eef-aila-lesson-planning-rct.md) · 对应模式 [P04 AI 出初稿，教师做本土化与把关](../../patterns/P04-ai-drafts-teacher-localizes.md)

## 原研究里有什么

【原文】ATC-016 论文表 2（PDF 第 6 页）给出的提示词结构：

> Role + target grade + music topic + 5E phase + student level + learning objective + AI-use boundary

每个 5E 环节最多三轮 AI 提问，所有 AI 内容都要检查学科准确性、对学生是否合适、课堂上是否可行。

出处：Li (2026), *Frontiers in Psychology*, doi:10.3389/fpsyg.2026.1941445，CC BY 4.0。

【出处】ATC-015：职前教师按 5E 的五个环节分别向 ChatGPT 提问，再筛选、改写、本土化。AI 在导入和拓展环节最有帮助，在探索和解释环节常常深度不够或不合学段，例子也常脱离本地情境。

【出处】ATC-001：Aila 基于与国家课程对齐的 Oak 资源生成，教师全程保留控制权。

> **以下模板是【编者改编】**：在 ATC-016 结构基础上把“音乐主题”泛化为任意学科，并加入 ATC-015 的“本地情境”和 ATC-001 的“依据材料”。

## 中文模板

每个环节单独发一次。下面以“导入”为例，换环节时只改【环节】和【这一环节要什么】。

```text
【角色】你是一位有经验的[学科]教师，熟悉[课程标准/教材版本]。
【学段】[年级]，[班级人数]人，[学生已有基础]。
【主题】[本课主题]
【学习目标】学完后学生能够：[1–2 条可检测的目标]
【环节】5E 的“导入（Engage）”
【这一环节要什么】一个 5 分钟内的活动，引起好奇并暴露学生已有想法。给我 3 个备选。
【本地情境】学校位于[城市/乡村]，学生熟悉[本地场景]，教室有[可用器材]，没有[缺少的条件]。
【依据材料】[粘贴课程标准相关条目或你已有的教案片段]
【AI 使用边界】这一环节学生[不使用 AI / 可以用 AI 做……，用完要……核查]。
请只写这一个环节，不要写整份教案。
```

各环节的“这一环节要什么”参考：

| 环节 | 可以要 | 【出处】ATC-015 的提醒 |
|---|---|---|
| 导入 | 类比、生活现象、引发冲突的问题 | AI 帮助最突出 |
| 探索 | 学生动手的活动、所需器材、分组方式 | 常深度不够、探究导向弱 |
| 解释 | 概念讲解顺序、常见误区 | 常与学段不匹配 |
| 拓展 | 迁移任务、跨学科联系 | AI 帮助最突出 |
| 评价 | 3–5 道检测题、评价标准 | — |

## English template

Send one request per phase.

```text
[ROLE] You are an experienced [subject] teacher familiar with [curriculum/standard].
[LEARNERS] [grade], [class size] students, [prior knowledge].
[TOPIC] [lesson topic]
[OBJECTIVE] By the end, students can: [1–2 measurable objectives]
[PHASE] 5E "Engage"
[WHAT THIS PHASE NEEDS] A 5-minute activity that sparks curiosity and surfaces prior ideas. Give me 3 options.
[LOCAL CONTEXT] The school is in [place]; students know [local settings]; the room has [equipment] and lacks [constraints].
[BASIS] [paste curriculum statements or your existing lesson notes]
[AI-USE BOUNDARY] In this phase students [do not use AI / may use AI to ..., then check it by ...].
Write this phase only, not a whole lesson plan.
```

## 拿到初稿之后：三件事必须自己做

1. **换例子**：把远离学生的例子换成学生看得见的。【出处】ATC-015 中，一位参与者把 AI 建议的“沙漠峡谷”换成学校后面能看到沉积纹理的排水沟。
2. **核对每个算例和数据**：见 [AI 生成教学材料交付前审核清单](../checklists/ai-lesson-material-review.md)。
3. **写清 AI 使用边界**：学生什么时候可以用 AI、用完怎么核查。【出处】ATC-016 的六维评分中，这一项得分最低（3.56/5）。

建议保留“AI 初稿 + 教师修改批注”的对照稿，教研时一起看改了什么、为什么改。
