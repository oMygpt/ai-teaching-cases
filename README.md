# 全球 AI 辅助教学案例库（AI Teaching Cases）

> [English](README.en.md) · [网站](https://omygpt.github.io/ai-teaching-cases/) · [案例浏览](https://omygpt.github.io/ai-teaching-cases/browse.html)

收集**真正落地过**的全球 AI 辅助教学（教与学）案例，覆盖 K12、高校和终身学习。每个案例都**回到原始出处逐条核实**，并提炼出老师明天就能用的做法。

<!-- stats:start -->
目前收录 **19** 个案例（其中随机对照试验 9 个）、**6** 个教学模式，覆盖 **14** 个国家/地区和 1 个跨国项目（美国、中国、英国、新加坡、澳大利亚、土耳其、尼日利亚、德国、荷兰、跨国（146 个国家）、日本、韩国、菲律宾、智利、泰国）。学段分布：K12 5、高校 11、终身学习 3。9 个案例用免费工具即可复现。
<!-- stats:end -->

## 老师从这里开始

| 我想…… | 去哪里 |
|---|---|
| 马上就想用 AI 备课、出题、辅导学生 | [提示词库](toolkit/prompt-library/README.md)：66 条按场景和学科分类、可一键复制的提示词，多数有英文版 |
| 选一个适合教学的模型 | [模型评测](model-eval/README.md)：各类评测能说明什么、当前排行榜快照，老师自己 30 分钟的评测流程、学科测试题和在线评分表 |
| 不知道从哪儿看起 | [从这里开始](guides/start-here.md)：按身份（新手、已在用、教研组长、学校管理者、师范教育者、研究者）给出阅读路径 |
| 5 分钟看懂一个案例 | 每张案例卡最上面的**教师速读卡**：做了什么、效果如何、我可以怎么试、需要准备、最大的坑 |
| 按条件找案例 | [案例浏览](https://omygpt.github.io/ai-teaching-cases/browse.html)（学段、学科、证据强度、免费可复现、撤掉 AI 测过……）或 [案例索引](INDEX.md) |
| 知道哪些做法反复有效 | [教学模式](patterns/README.md)：把多个案例放在一起看，哪些做法在不同地方都有效、在哪里失效 |
| 直接拿走能用的东西 | [工具包](toolkit/README.md)：提示词模板、学生指导语、AI 素养第一课、课程 AI 使用说明、作业与评价改造、家长信、选型清单、教研工作坊包 |
| 按学科或用途看、看别人踩过的坑 | [专题](https://omygpt.github.io/ai-teaching-cases/topics/index.html) · [避坑清单](https://omygpt.github.io/ai-teaching-cases/pitfalls.html) · [怎么读懂证据](guides/reading-evidence.md) |
| 分享我自己的尝试 | [实践笔记](practice-notes/README.md)，没成功的也欢迎 |

## 六个教学模式

| 模式 | 证据强度 | 一句话 |
|---|---|---|
| [P01 教会用法，而不只是给工具](patterns/P01-teach-usage-not-just-access.md) | 中等 | 发链接没用；教学生“把 AI 当导师”的几条提示词，成绩才会变 |
| [P02 护栏导师：给提示，不给答案](patterns/P02-guardrailed-tutor-hints-not-answers.md) | 较强 | 无护栏的 AI 让练习分上去、考试分下来 |
| [P03 AI 模拟练习要配上结构化反馈](patterns/P03-simulation-plus-structured-feedback.md) | 初步 | 光和 AI 角色对话不够，每轮之后按量表反馈才有提升 |
| [P04 AI 出初稿，教师做本土化与把关](patterns/P04-ai-drafts-teacher-localizes.md) | 中等 | AI 备课省时间，但例子、算例和使用边界要老师自己把关 |
| [P05 撤掉 AI 再测一次](patterns/P05-test-without-ai.md) | 较强 | 用 AI 时的成绩、满意度都不能说明学会了 |
| [P06 把 AI 对话记录当作学情数据](patterns/P06-chat-logs-as-learning-data.md) | 初步 | 对话记录能暴露卡点和“直接要答案” |

证据之间的冲突和空白见 [开放问题](patterns/open-questions.md)。

## 我们怎么保证可信

- **只收真案例**：真实场景（谁、何时、何地、多少人）+ 具体做法 + 效果证据 + 局限。厂商宣传、概念文章、二手转述不收。
- **数字都有页码**：每张卡的“关键数字定位”写明每个数字在原文第几页、哪张表。
- **出处和推论分开**：给老师的每条建议都标【出处】（原文这么说）或【推论】（编者的判断）。
- **负面结果照写**：19 个案例中有 6 个是负向、无差异或混合结果。
- **证据强度透明**：0–5 分，规则公开（[SCHEMA.md §5](SCHEMA.md)），不是官方评级。
- **期刊把关**：疑似劫持期刊不收；不在任何认可名单中的期刊要人工核查。
- **公开更正**：发现错误请[提交纠错](https://github.com/oMygpt/ai-teaching-cases/issues/new?template=correction.yml)，所有更正都记录在页面上。流程见 [审核与更正](docs/review-process.md)。

## 我们还缺什么

- **普通老师的实践**：19 个案例中只有 4 个由普通任课教师在常规教学中实施，其余主要由研究团队主导。
- **非英语原始资料**：目前全部案例的原始出处都是英文。
- **长期效果**：几乎所有研究只测了短期结果。
- **UNESCO 教师 AI 能力框架**15 项能力中有 6 项还没有案例，见 [对应表](docs/frameworks/unesco-ai-cft.md)。

能补上这些的，请[推荐案例线索](https://github.com/oMygpt/ai-teaching-cases/issues/new?template=case-lead.yml)或[投稿实践笔记](https://github.com/oMygpt/ai-teaching-cases/issues/new?template=practice-note.yml)。

## 目录结构

```
ai-teaching-cases/
├── cases/                 案例卡（k12/、higher-ed/、lifelong/）
├── patterns/              跨案例教学模式（中英文）与开放问题
├── toolkit/               提示词库（prompt-library/）、学生指导语、清单、量规、教案、规则模板、教研流程
├── model-eval/            模型评测：评测方法与老师自测流程
├── guides/                从这里开始、怎么读懂证据、术语表、常见问题
├── web/                   网站首页模板（只用于网站）
├── practice-notes/        一线教师实践笔记（未经实证）
├── research-digest/       研究速递
├── translations/          其他语言版本（试点：西班牙语、土耳其语、日语）
├── newsletter/            月度通讯
├── reports/               半年度证据报告
├── data/                  开放数据 cases.json、patterns.json
├── INDEX.md / INDEX.en.md 案例索引（自动生成）
├── SCHEMA.md              案例卡规范（v3）
├── templates/             案例卡、模式页模板
├── docs/                  审核流程、作者联络、投稿表单、UNESCO 对应、网站、Notion 同步
├── sources/               采集信源
├── candidates/            候选线索池（自动采集 + 初筛）
└── scripts/               校验、索引、数据导出、网站构建、采集与初筛脚本
```

## 维护者

- 新增案例：见 [CONTRIBUTING.md](CONTRIBUTING.md) 与 [SCHEMA.md](SCHEMA.md)，核查清单见 [审核与更正](docs/review-process.md)。
- 校验与生成索引：`python3 scripts/validate_cases.py --index`（需要 PyYAML）。
- 自动采集与初筛：`python3 scripts/run_intake_pipeline.py --days 30`，详见 [scripts/README.md](scripts/README.md) 与 [采集渠道调研](docs/channels-strategy.md)。线索只是线索，回到原始出处核实后才写成案例卡。
- 网站：见 [docs/site.md](docs/site.md)；发布到公开仓库：见 [docs/publishing.md](docs/publishing.md)。
- Notion 同步：见 [docs/notion-sync.md](docs/notion-sync.md)。

## 许可与引用

- 案例卡、模式页、工具包等文字内容：[CC BY 4.0](LICENSE)，注明出处即可自由使用和改编。
- 脚本代码：[MIT](LICENSE-CODE)。
- 引用的第三方原文（如论文附录中的提示词）版权仍属原作者。
- 引用本库：见 [CITATION.cff](CITATION.cff)。

仓库中不包含任何密钥或令牌。
