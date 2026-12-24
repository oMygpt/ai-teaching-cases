# 术语表 Glossary

> 本库常用词的白话解释。English terms are given alongside each entry.

## 研究与证据 Research and evidence

| 术语 | English | 白话解释 |
|---|---|---|
| 随机对照试验（RCT） | Randomised controlled trial | 随机决定谁用、谁不用，再比较两组。最能说明“是这个做法带来的变化” |
| 准实验 | Quasi-experiment | 有对照组，但不是随机分的，例如两个平行班 |
| 对照组 | Control group | 不用这项做法、用来比较的那组学生 |
| 交叉设计 | Crossover design | 两组先后都用一次、都不用一次，互相做对照（ATC-003） |
| 效应量、标准差（SD） | Effect size, standard deviation | 用“提高了多少个标准差”表示效果大小，便于跨研究比较，见 [怎么读懂证据](reading-evidence.md) |
| 自选偏差 | Self-selection bias | 自愿使用的学生本来就和不用的学生不一样，结果不能都算到工具头上 |
| 预注册 | Pre-registration | 研究开始前公开写好要检验什么、怎么分析，防止事后挑结果（ATC-012 的实验室实验） |
| 独立评估 | Independent evaluation | 由开发者以外的机构评估（ATC-001 由 NFER 评估） |
| 迁移测验、延迟测验 | Transfer test, delayed test | 换一种题型、或过一段时间再测，检验是真学会还是一时记住 |
| 撤掉 AI 测 | Tested without AI | 学生在**不能用 AI** 的条件下接受测验。本库最看重的证据信号，见 [P05](../patterns/P05-test-without-ai.md) |
| 证据强度分 | Evidence score | 本库的 0–5 分启发式评分，规则公开，不是官方评级 |
| 【出处】/【推论】 | [Source] / [Inference] | 原文这么说 / 编者的判断 |
| 结构化临床考核（OSCE） | Objective structured clinical examination | 医学教育中用标准化病人和评分表考核临床技能（ATC-010） |

## AI 用法 How AI is used

| 术语 | English | 白话解释 |
|---|---|---|
| 苏格拉底式导师 | Socratic tutor | 用提问引导学生自己想出来，而不是直接告诉答案 |
| 护栏 | Guardrails | 写进提示词或系统的限制，例如“只给提示、不给答案”“只回答本课内容”，见 [P02](../patterns/P02-guardrailed-tutor-hints-not-answers.md) |
| 拐杖效应 | Crutch effect | 有 AI 时做得好、撤掉 AI 后做得更差（ATC-007） |
| 替代式使用 / 补充式使用 | Substitutive / complementary use | 让 AI 代做 / 让 AI 讲解帮助自己做（ATC-012） |
| 系统提示词 | System prompt | 学生看不到、预先写给 AI 的指令，决定它的角色和规则 |
| 定制 GPT、智能体 | Custom GPT, agent | 预先放好指令和课程资料、专门用于某门课或某项任务的 AI 助手（ATC-004、ATC-018） |
| 幻觉 | Hallucination | AI 一本正经地说出错误或编造的内容 |
| 对话记录 | Chat log | 学生与 AI 的完整对话，可以用来了解学生卡在哪里，见 [P06](../patterns/P06-chat-logs-as-learning-data.md) |
| 人在回路 | Human in the loop | 关键环节由人审核把关，例如教师审核 AI 生成的材料再交给学生（ATC-014） |
| 本土化 | Localisation | 把 AI 生成的通用内容改成适合自己学生、本地情境的版本，见 [P04](../patterns/P04-ai-drafts-teacher-localizes.md) |
| 模型时代 | Model era | 案例用的是哪一代模型。模型更新后，结论可能变化 |

## 教学与课程 Teaching and curriculum

| 术语 | English | 白话解释 |
|---|---|---|
| 两轨评估 | Two-lane assessment | 悉尼大学的做法：安全评估不用 AI，检验学会没有；开放评估允许用 AI，帮助学习。见 [作业与评价改造指南](../toolkit/assessment/assessment-redesign.md) |
| 5E 教学模式 | 5E model | 吸引、探索、解释、拓展、评价五个环节的探究式教学（ATC-015） |
| TPACK | TPACK | 技术、教学法与学科知识整合的教师知识框架（ATC-016） |
| 大规模开放在线课程 | MOOC | 面向公众、人数很多的在线课程（ATC-006、ATC-013） |
| UNESCO 教师 AI 能力框架 | UNESCO AI Competency Framework for Teachers | 联合国教科文组织 2024 年发布的教师 AI 能力框架，见 [对应表](../docs/frameworks/unesco-ai-cft.md) |
