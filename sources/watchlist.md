# 全球多语区采集源清单（Watchlist）

用于持续发现候选案例。**进入清单不代表收录**：任何候选都要回到原始出处核实，并满足 README 中的“真案例”门槛后才能写成案例卡。

> 链接检查日期：2026-12-22。标注“脚本访问返回 403”的站点对自动抓取有限制，人工用浏览器打开即可。

## 1. 北美高校教学中心

| 来源 | 链接 | 关注点 |
|---|---|---|
| UC Berkeley Center for Teaching and Learning | https://teaching.berkeley.edu/ | AI 教学指南、教师实践分享 |
| Stanford Center for Teaching and Learning | https://ctl.stanford.edu/ | 课程层面的 AI 实践 |
| Carnegie Mellon Eberly Center | https://www.cmu.edu/teaching/ | 教学研究与 AI 学习模块评估 |
| Harvard Bok Center for Teaching and Learning | https://bokcenter.harvard.edu/ | 哈佛教学创新（脚本访问返回 403） |
| University of Michigan CRLT | https://crlt.umich.edu/ | 教学中心资源（脚本访问返回 403） |
| University of Toronto | https://www.viceprovostundergrad.utoronto.ca/ | 本科教学与 AI 相关实践 |

## 2. 欧洲 / 英国 / 国际组织

| 来源 | 链接 | 关注点 |
|---|---|---|
| Education Endowment Foundation（EEF） | https://educationendowmentfoundation.org.uk/ | 英国教师/学生学习的随机对照评估，如 Aila、ChatGPT 备课试验 |
| Oak National Academy（Aila） | https://labs.thenational.academy/ | 英国公立 AI 备课工具及其更新 |
| UK Department for Education | https://www.gov.uk/government/organisations/department-for-education | 英国教育部关于生成式 AI 的政策与研究 |
| Jisc | https://www.jisc.ac.uk/ | 英国高校数字化与 AI 实践（脚本访问返回 403） |
| OECD：AI and education | https://www.oecd.org/en/topics/sub-issues/artificial-intelligence-and-education-and-skills.html | 跨国比较与政策报告（脚本访问返回 403） |
| UNESCO Digital education / AI | https://www.unesco.org/en/digital-education | 全球框架与国家案例 |

## 3. 新加坡 / 日本 / 韩国

| 来源 | 链接 | 关注点 |
|---|---|---|
| Schoolbag（新加坡教育部官方媒体） | https://www.schoolbag.edu.sg/ | 新加坡学校一线 AI 教学实践报道 |
| Singapore Student Learning Space（SLS）Info-Site | https://www.learning.moe.edu.sg/ | SLS 的 AI 功能说明与教师指南 |
| Singapore Ministry of Education | https://www.moe.gov.sg/ | 政策与试点信息 |
| 日本文部科学省（MEXT） | https://www.mext.go.jp/ | 生成 AI 在学校教育中的使用指南与试点校成果 |
| 韩国教育开发院（KEDI） | https://www.kedi.re.kr/ | 韩国教育政策与研究 |
| 韩国教育学术情报院（KERIS） | https://www.keris.or.kr/ | 韩国数字教育与 AI 教育平台 |

## 4. 中文高校与教研平台

| 来源 | 链接 | 关注点 |
|---|---|---|
| 中华人民共和国教育部 | https://www.moe.gov.cn/ | “人工智能+教育”政策、试点与典型案例 |
| 国家高等教育智慧教育平台 | https://www.smartedu.cn/ | 高校课程与教学案例 |
| 中国教育新闻网 | https://www.edu.cn/ | 高校与中小学 AI 教学实践报道 |
| 中央电化教育馆 / 国家数字教育资源 | https://www.ncet.edu.cn/ | 基础教育数字化与 AI 应用案例 |

## 5. 一线教师与学习者社区（X / Reddit / 博客 / 媒体）

| 来源 | 链接 | 关注点 |
|---|---|---|
| Reddit r/Teachers | https://www.reddit.com/r/Teachers/ | K12 教师的 AI 使用实录与吐槽 |
| Reddit r/Professors | https://www.reddit.com/r/Professors/ | 高校教师的 AI 作业、评估实践 |
| Reddit r/languagelearning | https://www.reddit.com/r/languagelearning/ | 成人自学者用 AI 学语言的复盘 |
| One Useful Thing（Ethan Mollick） | https://www.oneusefulthing.org/ | 高校课堂 AI 应用与教学实验讨论 |
| Times Higher Education | https://www.timeshighereducation.com/ | 全球高校 AI 教学报道 |
| Inside Higher Ed | https://www.insidehighered.com/ | 北美高校 AI 教学报道 |
| The Hechinger Report | https://hechingerreport.org/ | 美国 K12 教育报道 |
| X（Twitter） | https://x.com/ | 搜索关键词如 “AI tutor classroom results”、“AI 备课 实践”、“生成AI 授業 実践”；X 运营暂停期间仅作只读检索 |

## 采集与记录建议

1. 每条候选先记下：标题、原始链接、国家/地区、学段、视角、发现日期。
2. 打开原始出处，确认四项门槛（真实场景、具体做法、效果证据、踩坑与局限）；只有二手转述时继续追溯原始来源。
3. 合格后复制 `templates/case-template.md` 写成案例卡，运行 `python3 scripts/validate_cases.py --links --index`。
4. 注意地域平衡：优先补充目前缺少的中国、日本、韩国、欧洲大陆、拉美、非洲案例，以及终身学习中的职业技能再培训案例。

## 6. 渠道分层与自动采集（2026-12-22 起）

完整调研见 [docs/channels-strategy.md](../docs/channels-strategy.md)。自动采集的结构化信源清单在 [feeds.json](feeds.json)，按层级配置：

| 层级 | 信源 | 方式 |
|---|---|---|
| L1 | OpenAlex | API，8 组 `title.search` 检索（对照/准实验、负向结果、全球南方、K12、教师侧、终身学习、东亚、教育 AI 宽口径），排除撤稿与 review 类型 |
| L1 | Computers & Education、C&E: AI、Learning and Instruction | ScienceDirect RSS（无逐条日期，保留全部条目交给后续筛选） |
| L1 | BJET | Wiley RSS |
| L1 | arXiv cs.CY + cs.HC | arXiv API 按提交日期回溯（RSS 只有最近一次公告，作兜底） |
| L1 | EdArXiv | OSF API 按发布日期翻页 |
| L1/L2 | ERIC | API，超时重试，失败不影响其他源 |
| L1 | PaperDaily 主题 T14414 | 本地 CLI 只读列表，不调用问答接口；不可用时跳过 |
| L2 | Jisc 国家 AI 中心、EdTech Hub、OECD 教育博客 | RSS |
| L3 | Teaching@Sydney、NUS Teaching Connections、HKU TALIC、MIT TLL | RSS |

上面第 1–5 节中没有 RSS/API 的来源（EEF、J-PAL、IPA、MEXT 试点校、教育部典型案例、清华专栏、社区等）仍按人工或每月定向检查处理。

**候选线索池**：自动采集的结果经规则粗筛和 Qwen 两级初筛后进入 `candidates/pool.jsonl`（可读汇总 `candidates/POOL.md`），并同步高分候选到 Notion「候选线索池」：https://app.notion.com/p/43e58c9276f781438575eae912a7d1de 。线索池里的条目不是正式案例，需按上文“采集与记录建议”回到原始出处核实。
