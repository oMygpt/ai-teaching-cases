# 更新记录 Changelog

> 每次发布的主要变化。案例卡的更正记录写在各自卡片的“核查记录”里，流程见 [审核与更正](docs/review-process.md)。

## 启用独立域名（2026-12-25）

- 网站地址改为 https://aiedu.chunlin.ch/ ，原 github.io 地址自动跳转。

## 提示词实测与修订（2026-12-25）

- 66 条提示词各填入模拟的教学材料，在 Claude Sonnet 与 Haiku 两个模型上试运行；多轮对话中的老师和学生由模型扮演。未用国产模型、未经真实课堂检验。
- 按试运行结果修订：PL-05（不用学生真名）、PL-36（同一知识点最多再试 2 次）、PL-39 通用模板（中途要答案也不给）、PL-51（不推测学生的态度和品质）、PL-76 与 PL-78（每次只问一个问题，不拆小问）。

## 2026-12-25 · 提示词与模型评测扩充

- 新增 [进阶路线](guides/roadmap.md)：5 个阶段、5 题自测，工具包和评测页尾给出“下一步”。
- 首页与全站：加顶部导航标签栏，提高颜色对比度，修正英文页语言标记。
- 新增 [提示词速查页](toolkit/prompt-library/browse.md)：搜索、按类别和使用者筛选、填空后复制。
- 提示词库从 50 条增加到 66 条：[分学科](toolkit/prompt-library/08-subjects.md) 10 条、[差异化支持与班级工作](toolkit/prompt-library/09-inclusion-class.md) 6 条；新增 5 套 [组合用法](toolkit/prompt-library/workflows.md)。新增条目没有经过实证检验。
- 模型评测新增 [学科测试题](model-eval/test-bank.md)（5 套）、[在线评分表](model-eval/scoresheet.md)、8 项 2026 年研究的解读和“看评测先问五个问题”；评测流程加入可选的加强版施压话术。

## 2026-12-24 · 提示词库与模型评测

- [提示词库](toolkit/prompt-library/README.md)：50 条可一键复制的提示词，分备课、出题与测评、反馈与批改、给学生用、课堂活动、沟通与事务、教研 7 类，中英双语。来源包括 Lilach 与 Ethan Mollick 的提示词库（CC BY 4.0）、Google LearnLM 系统指令示例（Apache 2.0）、ATC-018 原文提示词，以及依据本库案例编写的模板。
- 新栏目 [模型评测](model-eval/README.md)：把现有评测分成学科知识、教学法知识、辅导行为、安全与发展适宜性、真实学习效果五层，附 2026-12-24 的排行榜快照；[老师自己的模型评测](model-eval/teacher-eval-protocol.md)：30–60 分钟、10 道题、50 分评分表。
- 补充中国《中小学生成式人工智能使用指南（2025 年版）》的相关规定（家长信、常见问题、选型清单）。
- [关于我们](docs/about.md) 写入利益声明。
- 核对并更正引用：Gallup/沃尔顿调查数字改为引用原报告；Kraft（2020）效应量分档注明适用于 preK–12；UNESCO 年龄建议改为“建议各国考虑 13 岁的年龄限制”；补充悉尼大学 2025 年起默认允许 AI 的规定。

## 2026-12-24 · 面向老师的网站

- 新首页：按“我想用 AI 做……”进入，列出最新案例和三个最重要的发现。
- [从这里开始](guides/start-here.md)：按身份（新手、已在用、教研组长、学校管理者、师范教育者、研究者）给出阅读路径。
- 自动生成的专题页（按学科、学段、AI 用途）、避坑清单、标签页。
- 每张案例卡底部新增：相关模式、相关工具、其他语言版本、同专题、引用格式和纠错入口。
- [怎么读懂证据](guides/reading-evidence.md)、[术语表](guides/glossary.md)、[常见问题](guides/faq.md)、[关于我们](docs/about.md)。
- 工具包新增 6 份：[AI 素养第一课](toolkit/lessons/ai-literacy-first-lesson.md)、[课程 AI 使用说明模板](toolkit/policies/course-ai-use-statement.md)、[作业与评价改造指南](toolkit/assessment/assessment-redesign.md)、[给家长的一封信](toolkit/communication/parent-letter.md)、[选择 AI 教学工具的检查清单](toolkit/checklists/choosing-an-ai-tool.md)、[教研工作坊包](toolkit/pd/teacher-workshop-kit.md)。
- 案例浏览卡片上新增成本、教师准备量、是否撤掉 AI 测过三个标识；新增打印样式。
- 设计依据见 [网站设计](docs/site-design.md)。

## 2026-12-23 · 公开发布

- 公开仓库迁移到 [oMygpt/ai-teaching-cases](https://github.com/oMygpt/ai-teaching-cases)，网站上线。
- 案例卡规范升级到 v3：中英文教师速读卡、证据字段、关键数字定位；19 张卡对照原文回填。
- 新增 6 个教学模式与开放问题（中英双语）、10 份工具包物料、UNESCO 教师 AI 能力框架对应表。
- 新增投稿渠道、审核与更正流程、开放数据、CC BY 4.0 许可、多语言试点（西班牙语、土耳其语、日语）、通讯第 1 期、2026 年下半年证据报告。

## 2026-12-22 · 建库

- 收录标准、模板、校验与索引脚本；首批案例扩充到 19 个，覆盖 14 个国家和 1 个跨国项目。
- 自动采集与候选线索池。

---

English: 2026-12-24 adds the teacher-facing site (home page, start-here paths, topic pages, pitfall digest, tags, related links on every case, evidence guide, glossary, FAQ, About) and six toolkit items. 2026-12-23 was the public launch with schema v3, patterns, toolkit and open licence. 2026-12-22 set up the library.
