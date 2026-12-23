# 全球 AI 辅助教学（教与学）案例库：可靠且广泛的采集渠道深度调研

- 调研日期：2026-12-22（新加坡时间）
- 适用项目：全球 AI 辅助教学案例库（公开仓库 GitHub oMygpt/ai-teaching-cases；维护源仓库 alonegg/ai-teaching-cases（私有）+ Notion 数据库）
- 核实方式：本文列出的每个链接都在调研当天用 curl 或 WebFetch 实际请求过，并记录了返回状态。标注说明：
  - **可访问**：脚本请求返回 200，且拿到了页面或订阅内容。
  - **反爬**：脚本请求返回 403/429 或 Cloudflare 验证页，但搜索结果能确认页面存在。这类站点改为人工浏览，或改用它的 API/RSS。
  - **连接失败**：本机连不上（超时或 SSL 错误），未能确认。
- 归档说明：2026-12-22 从调研原稿归档进仓库。第 1 周计划已落地为 `sources/feeds.json`、`scripts/fetch_candidates.py`、`scripts/screen_candidates.py`、`scripts/run_intake_pipeline.py` 和 `candidates/` 线索池，用法见 README「自动采集与候选线索池」。

---

## 0. 核心结论（先看这里）

1. **可靠性的关键不是"找更多网站"，而是把渠道分层，并给每层定好证据用途。**
   - L1 学术实证和 L2 独立第三方评估负责"效果可信"。
   - L3 高校教学中心负责"设计细节"。
   - L4 一线社区只负责"发现线索"。
   - L5 投稿负责"补盲区"。
2. **广泛性的最大风险是来源结构造成的偏差。** 案例库在本次调研期间已从 6 条扩充到 13 条，新增了中国（2）、土耳其、尼日利亚、德国、荷兰等，但仍没有日本、韩国、拉美案例，终身学习和"教"视角也偏少（见 3.1）。
   - OpenAlex 统计显示，2025 年以来"AI in Education"主题的论文按机构国家排，中国（15,403）、印尼（14,017）、美国（12,302）、印度（8,087）居前。**非英语地区的产出其实很多，缺的是采集渠道。**
   - 这些论文里大量是感知调查或低质量期刊，所以"广泛"必须和"严格初筛"同时做。
3. **最值得马上接入的自动化源是这几类：**
   - 期刊 RSS：Computers & Education、C&E: AI、BJET、Learning and Instruction。
   - 预印本：arXiv cs.CY/cs.HC 的 RSS、EdArXiv 的 OSF API。
   - 检索 API：OpenAlex（按标题、主题、机构国家组合过滤）、ERIC API。
   - 机构博客 RSS：Jisc 国家 AI 中心、Teaching@Sydney、NUS Teaching Connections、HKU TALIC、MIT TLL、EdTech Hub。
   - 用户自己的 PaperDaily（主题 T14414）。
   - 这些源的共同点是**结构化、可增量拉取、噪音可控**。
4. **初筛交给 Qwen（qwen-llm，走用户的阿里云 token 套餐），Bot 只看结果摘要。** 每条候选输出结构化 JSON，判断是否具备时间、地点、人员、做法、效果、局限。Bot 只深读通过初筛的少数条目，这样用量最省。
5. **一线社区（Reddit、知乎、X、HN）一律先进"线索池"，不能直接入库。** 必须追溯到原始出处，并满足升级条件，才能成为正式案例。

---

## 1. 与现有案例库的衔接

现有仓库（只读查看，截至 2026-12-22 12:30 左右新加坡时间，另一流程已升级到 schema v2）：
- 13 条案例：K12 4 条、高校 6 条、终身学习 3 条。
- 国家/地区 10 个：美国 3、中国 2，土耳其、尼日利亚、德国、新加坡、澳大利亚、英国、荷兰各 1，另有 1 条跨国（146 个国家）。
- 视角：教 1、学 6、教与学 6。
- 证据严谨度改为五级：随机对照试验（RCT）/ 准实验或对照评估 / 大规模运行数据分析 / 系统化课程实证报告 / 定性访谈与一线案例。其中 RCT 7 条。
- 新增分类维度"AI 角色特性"（苏格拉底式导师、反馈与批改助手、备课与教学设计助手等）和"落地形态"。
- 正文固定为 8 个小节，第一节"基本档案"记录时间、地点、人员与覆盖面；收录门槛仍是真实场景、具体做法、效果证据、踩坑与局限。
- 注意：尼日利亚 Edo 州案例已入库（ATC-008），土耳其高中数学实验也已入库（ATC-007）。下文把它们作为渠道示例时，实际价值在于这些渠道还能持续产出同类案例。

本方案**不改动现有 schema**，只在渠道和流程层面补充三件事：
- 线索池：候选线索的暂存区。
- 信源等级：在现有 evidence_level 之外，另记"谁出的证据"。
- 覆盖配额：按维度设目标比例。

这三项将来可以由负责仓库的流程决定是否落地。

---

## 2. 五层全球渠道图谱

### L1 学术实证与预印本（严谨度最高，适合挖 RCT、准实验、大规模实证）

#### 2.1.1 核心期刊与会议（已核实）

| 来源 | 入口 | 可追踪方式（已实测） | 状态 | 价值与局限 |
|---|---|---|---|---|
| Computers & Education（Elsevier） | https://www.sciencedirect.com/journal/computers-and-education | RSS：https://rss.sciencedirect.com/publication/science/03601315 | RSS 200（12 条）；期刊页对脚本 403 | 教育技术领域顶刊，课堂实证多。RSS 只有最新 12 条左右，需要每周拉 |
| Computers and Education: Artificial Intelligence | — | RSS：https://rss.sciencedirect.com/publication/science/2666920X | 200（81 条） | 开放获取，AI 教育专题，综述占比偏高，需要过滤掉 review |
| British Journal of Educational Technology（BJET） | https://bera-journals.onlinelibrary.wiley.com/journal/14678535 | RSS：https://bera-journals.onlinelibrary.wiley.com/feed/14678535/most-recent | RSS 200（42 条）；期刊页反爬 | 近期有"人类辅导 vs 生成式 AI 辅导 vs 自主搜索"随机实验等 |
| Learning and Instruction | https://www.sciencedirect.com/journal/learning-and-instruction | RSS：https://rss.sciencedirect.com/publication/science/09594752 | 200（49 条） | 学习科学视角，AI 相关文章较少，但质量高 |
| 其他教育技术期刊：IJAIED、Education and Information Technologies、Journal of Computer Assisted Learning、Internet and Higher Education、ETR&D、Journal of Learning Analytics、Language Learning & Technology | 通过 OpenAlex 按 source id 过滤（见 2.1.3） | OpenAlex API | 200 | 覆盖面广，质量参差，适合作为补充池 |
| ACM Learning at Scale（L@S） | https://learningatscale.hosting.acm.org/ | OpenAlex source S7407087266 | 官网对脚本 403；OpenAlex 可查 | 大规模在线学习实证，LLM 摘要给教师的随机田野实验等 |
| LAK（Learning Analytics & Knowledge） | https://dl.acm.org/proceedings | OpenAlex source S7407086742 | ACM DL 反爬；OpenAlex 可查 | 学习分析与 AI 反馈 |
| AIED 会议 | https://link.springer.com/conference/aied | Springer LNCS 论文集；期刊 IJAIED（OpenAlex S171267539） | 200 | AI 教育专门会议 |
| SIGCSE（计算机教育） | — | OpenAlex source S4363608709 | OpenAlex 可查 | 编程教学中的 AI 助教、AI 使用研究 |
| CHI（教育相关子方向） | — | OpenAlex source S4363607743，再按标题关键词过滤 | OpenAlex 可查 | 交互设计细节丰富，但教育实证比例低 |
| EDM（Educational Data Mining） | — | OpenAlex source S4306418235 | OpenAlex 可查 | 偏算法，需严格筛"真实学习者" |
| EdArXiv（OSF 上的教育学预印本） | https://osf.io/preprints/edarxiv | API：https://api.osf.io/v2/preprints/?filter[provider]=edarxiv&sort=-date_published | 200（API 返回 JSON） | 含非英语预印本（实测最新条目里有葡萄牙语）。未经同行评审 |
| arXiv cs.CY / cs.HC | https://info.arxiv.org/help/rss.html | RSS：https://rss.arxiv.org/rss/cs.CY 、https://rss.arxiv.org/rss/cs.HC 、合并 https://rss.arxiv.org/rss/cs.CY+cs.HC ；API：https://export.arxiv.org/api/query | 200 | 更新快。cs.CY 噪音大（含 workshop 通知等），必须关键词过滤 |
| NBER 工作论文（教育经济学） | https://www.nber.org/ | RSS：https://www.nber.org/rss/new.xml | 200（20 条，全学科） | 因果识别严谨，但 AI 教育论文少，需关键词过滤 |
| SSRN（含 Education Research Network） | https://www.ssrn.com/ | 官网对脚本返回 403 "Content Blocked"；改经 OpenAlex 检索（实测 OpenAlex 结果中有 SSRN 预印本，如 "When AI Tutors Speak: Evidence from a Randomized Field Experiment"） | 官网反爬 | 经济学、管理学方向的教育实验预印本 |
| ERIC（美国教育部教育文献库） | https://eric.ed.gov/?api | API：https://api.ies.ed.gov/eric/?search=...&rows=... | 200（偶发 504 超时，需重试） | 覆盖期刊、报告、学位论文，含大量灰色文献 |
| Nature / Scientific Reports / PNAS 的教育实验 | 通过 OpenAlex 或 PaperDaily 按关键词检索 | — | — | 高影响力 RCT 常发在这里，例如哈佛 PS2（Scientific Reports）、土耳其高中数学"无护栏生成式 AI 损害学习"（PNAS，搜索结果可见，页面反爬） |

#### 2.1.2 用户已有的 PaperDaily（实测）

- 通过 user-paperdaily 连接器实测：
  - 主题 **T14414 "Artificial Intelligence in Education"** 可以直接列出论文。
  - 按年份过滤 year_from=2025，返回的最新论文日期到 2026-12-21。
- 实测观察：最新 40 条里，大量是感知、态度类研究和非英语（如乌兹别克语）论文，还有不少综述。**所以 PaperDaily 适合作为"广撒网"的每日增量源，但必须接 Qwen 初筛。**
- 可用能力：
  - 按主题、子领域列出论文（list_papers）。教育相关子领域：3304 Education、3204 Developmental and Educational Psychology、1709 HCI。
  - 按 DOI 或 arXiv 号查详情。
  - 引用关系（in/out）和相似论文：适合对已入库的标杆案例（如哈佛 PS2、EEF Aila）做**引文滚雪球**，找同一问题的后续研究和反例。
  - 自然语言问答 Ask：有每日额度（免费档 5 次/天），只适合偶尔深挖，不适合批量。
- 注意：list_papers 的标题子串过滤 q 必须配合主题或子领域使用。本次在子领域 3304 下用 "classroom" 等词测试返回 0 条，可能是匹配规则问题，接入前需要再测。

#### 2.1.3 用 OpenAlex 精准筛"真实课堂实证"（实测查询与结果）

OpenAlex API 无需注册即可调用。实测返回提示：无 key 时共享同一网络 IP 的免费额度，申请免费 key 后额度更高。做每日增量完全够用。

**关键经验：用 title.search（只匹配标题）比全文检索精确得多。**
- 用 search 参数做全文检索时，"AI + 学生 + 随机"这类组合返回 17 万条，噪音极大。
- 改成 title.search 组合后，结果降到几百条量级，而且大多确实是实验研究。

下面几组查询都已实测：

| 目的 | 过滤思路（filter 参数） | 实测命中数 | 结果质量观察 |
|---|---|---|---|
| 教育领域的 AI 对照/准实验 | from_publication_date:2025-01-01 + 子领域 3304 或 3204 + title.search:(生成式 AI / LLM / ChatGPT / AI tutor / AI chatbot) + title.search:(randomized / randomised / control group / quasi-experimental / field experiment / controlled) | 398 | 多为准实验或随机实验，夹少量感知研究 |
| 负向/风险结果 | 2024 年起 + 教育子领域 + AI 标题词 + title.search:(harm / detrimental / dependence / dependency / over-reliance / undermine / impair / cognitive offloading) | 520 | 命中"成瘾、认知卸载、过度依赖"等，适合补反面案例 |
| 顶刊 AI 文章 | 期刊 source id：C&E S4210172634、BJET S110346167、C&E:AI S4210183364、IJAIED S171267539 + AI 标题词 | 154（2025-06 起） | 含多篇系统综述，需剔除 review 类型 |
| 会议：L@S / LAK / CHI / EDM | source id：S7407087266、S7407086742、S4363607743、S4306418235 + AI 标题词 | 184（2025 起） | 有 L@S 关于学生依赖 GenAI 的研究等 |
| 全球南方机构 | 机构国家 NG/KE/IN/BR/ZA/PK/GH/ID/BD/CO/MX/PH/VN/EG/ET/TZ/RW + 教育子领域 + AI 标题词 | 8,846（2024 起） | 量大，感知类偏多，必须二次筛选 |
| K12 | 教育子领域 + AI 标题词 + title.search:(K-12 / school / primary / secondary / high school / pupils / children) | 2,015（2025 起） | 综述较多 |
| 教师侧（"教"视角） | AI 标题词 + title.search:(teachers / teacher / lesson planning / grading) | 3,019（2025 起） | 职前教师研究较多 |
| 终身学习/自主学习 | AI 标题词 + title.search:(self-directed / lifelong learning / adult learners / language learning / self-regulated / MOOC / online learners) | 1,055（2024 起） | 含语言自学者、成人学习者研究 |

按机构国家统计（group_by=authorships.countries，主题 T14414，2025 年起）前几名：CN 15,403、ID 14,017、US 12,302、IN 8,087、UZ 4,039、BR 3,792、TR 3,683、MY 3,388、ES 3,249、GB 2,908、KR 2,732。

**推荐的检索词组合思路（三层交集）：**
1. **技术词**：generative AI / large language model / LLM / ChatGPT / GPT-4 / AI tutor / chatbot / intelligent tutoring / AI feedback / AI-assisted。
2. **场景词（保证是真实学习者）**：students / classroom / pupils / teachers / learners / course / K-12 / undergraduate / lecture / homework / lesson planning / grading。
3. **证据词（保证有实证）**：randomized / randomised / RCT / controlled / quasi-experimental / field experiment / pre-post / learning outcomes / achievement / test scores。

再加两类**排除词**，用来过滤纯模型测评：benchmark、GPT-4 performance on exam、dataset、evaluation of LLMs on。

**其他 API：**
- Crossref：https://api.crossref.org/works 。实测按 ISSN 取期刊最新文章可用（C&E、BJET 都能取到），适合在 RSS 缺失时兜底补 DOI 和元数据。
- Semantic Scholar API：https://api.semanticscholar.org/graph/v1/paper/search 。本次无 key 请求返回 429 限流，需要申请 key 才能稳定使用，优先级低于 OpenAlex。
- arXiv API 示例（实测 200）：https://export.arxiv.org/api/query?search_query=abs:%22generative+AI%22+AND+abs:classroom+AND+(cat:cs.CY+OR+cat:cs.HC)

---

### L2 国际组织与各国官方评估/试点（覆盖广、公信力高，适合补 K12、公共教育和全球南方）

| 机构/项目 | 入口（已核实） | 状态 | 能提供什么 | 追踪方式与注意 |
|---|---|---|---|---|
| UNESCO AI in education | https://www.unesco.org/en/digital-education/artificial-intelligence ；总览 https://www.unesco.org/en/digital-education | 200 | 全球政策与国家实践、AI 素养框架（学生框架：https://www.unesco.org/en/articles/ai-competency-framework-students ） | 偏政策框架，案例颗粒度粗，用作背景与国家线索。UNESCO RSS 入口 /en/rss 返回 403 |
| UNESCO GEM 报告 2023《Technology in education》 | https://unesdoc.unesco.org/ark:/48223/pf0000386147_mon | 200 | 全球技术教育证据综述，含各国案例 | 年度更新，适合每月检查 |
| UNESCO IESALC（拉美高教） | https://www.iesalc.unesco.org/ | 本机连接失败（SSL）；搜索结果有其"拉美和加勒比地区高等教育中的 AI 实施"文章 | 拉美高教 AI 实践 | 需人工或换网络确认 |
| OECD Digital Education Outlook | OECD 官网对脚本 403；OECD 官方博客可访问：https://oecdedutoday.com/ （RSS https://oecdedutoday.com/feed/ ，200） | 博客 200 | 2026 年 1 月博客介绍了《Digital Education Outlook 2026》，提出无明确教学目标时 GenAI 可能导致"metacognitive laziness"（元认知惰性），是反面案例的重要论述来源 | 通过博客 RSS 追踪 OECD 教育动态 |
| World Bank 教育科技 | 专题 https://www.worldbank.org/en/topic/edutech ；博客 https://blogs.worldbank.org/en/education | 200 | 发展中国家实证。例如尼日利亚 Edo 州课后生成式 AI 辅导：https://blogs.worldbank.org/en/developmenttalk/addressing-the-learning-crisis-with-generative-ai--lessons-from- （200） | 博客页未发现 RSS，需定期抓列表页 |
| EdTech Hub | https://edtechhub.org/ （RSS https://edtechhub.org/feed/ ） | 200 | 低收入和中等收入国家教育科技证据，近期有"AI Pioneers"相关内容 | RSS 每周拉 |
| J-PAL | 教育部门 https://www.povertyactionlab.org/sector/education ；Project AI Evidence（PAIE）https://www.povertyactionlab.org/initiative/project-ai-evidence-paie ；RSS https://www.povertyactionlab.org/rss.xml | 200 | 随机评估。PAIE 明确把教育列为 AI 重点领域之一，并资助低收入和中等收入国家研究者做 AI 影响评估 | RSS 只有 2 条且是全领域，建议每月看 PAIE 页面 |
| IPA（Innovations for Poverty Action） | https://www.poverty-action.org/ ；P4T-Ed https://poverty-action.org/p4t-ed | 200 | P4T-Ed 与 Jacobs Foundation 合作，在加纳、哥伦比亚、科特迪瓦等地做教育科技影响评估 | 每月检查 |
| 英国 EEF | https://educationendowmentfoundation.org.uk/ （新闻 https://educationendowmentfoundation.org.uk/news ） | 200 | 独立 RCT，如 Aila 备课助手试验。EEF 还宣布了多项 AI 研究 | 新闻页未发现 RSS，每周抓新闻列表 |
| 英国 DfE | https://www.gov.uk/government/publications/generative-artificial-intelligence-in-education ；Atom https://www.gov.uk/search/news-and-communications.atom?organisations%5B%5D=department-for-education | 200 | 生成式 AI 在教育中的使用调查、教师态度研究 | Atom 可用，但内容是 DfE 全部新闻，需要关键词过滤 |
| 英国 Jisc 国家 AI 中心 | https://nationalcentreforai.jiscinvolve.org/wp/ （RSS https://nationalcentreforai.jiscinvolve.org/wp/feed/ ） | 200 | 高校与继续教育学院的 AI 案例。例如 2025 年启动的"AI in Marking and Feedback Pilot"，覆盖 Graide、Keath、TeacherMatic 等教育专用工具和通用 AI 的定制助手，并发布了阶段洞察（2026-05-20）和院校案例（Colchester Institute，2026-12-16） | **RSS 质量高，强烈推荐** |
| 美国 WWC（What Works Clearinghouse） | https://ies.ed.gov/ncee/wwc/ | 200 | 干预效果评审标准严格，但 AI 生成式工具的条目目前很少，适合作为证据评级方法的参照 | 每月检查 |
| 美国 Digital Promise | https://digitalpromise.org/ ；League of Innovative Schools https://digitalpromise.org/programs/league-of-innovative-schools/ | 200（其 /feed/ 只有 1 条 "Hello world!"，不可用） | 美国 K12 AI 基础设施项目、学校联盟实践 | 抓页面列表 |
| ISTE | https://iste.org/ai | 200 | 以课程资源和教师培训为主，案例证据弱 | 低优先级 |
| RAND 教育科技 | https://www.rand.org/topics/education-technology.html | 200（页面声明的 RSS 地址实测 0 条） | 美国教师和学校 AI 使用的全国性调查 | 每月检查 |
| 新加坡 MOE / Schoolbag / SLS | https://www.schoolbag.edu.sg/ ；https://www.learning.moe.edu.sg/ ；https://www.moe.gov.sg/ | 200 | Schoolbag 是教育部官方媒体，有学校一线 AI 实践报道（已入库的 Northoaks 案例即来自此） | 未发现 RSS，每周抓列表页 |
| 欧盟 | JRC https://joint-research-centre.ec.europa.eu/index_en ；European Education Area https://education.ec.europa.eu/ ；European Schoolnet https://www.eun.org/ ；欧委会数字战略 https://digital-strategy.ec.europa.eu/en/news/commission-publishes-guidelines-support-teachers-key-digital-education-priorities | 200 | 欧洲教师数字教育指南、学校层面的实践 | 每月检查 |
| 日本 MEXT | 生成 AI 试点校 https://leadingdxschool.mext.go.jp/r05/ai_school/ （列出各试点校并附"最終報告"）；领先 DX 学校 https://leadingdxschool.mext.go.jp/ （RSS https://leadingdxschool.mext.go.jp/top/feed/ ）；教育领域特化生成 AI 实证研究事业（含成果报告书 PDF）https://www.mext.go.jp/a_menu/shotou/zyouhou/detail/1416148_00009.htm | 200 | **试点校最终报告是日本 K12 一线案例的宝库**，有学校名、做法和成果 | 报告多为日文 PDF，可用 Qwen 翻译和抽取 |
| 韩国 KERIS | https://www.keris.or.kr/main/main.do ；研究报告列表 https://www.keris.or.kr/main/ad/pblcte/selectPblcteRRList.do?mi=1138 | 200 | 韩国数字教育、AI 数字教科书相关研究 | 韩文，需翻译。AI 数字教科书政策有争议（搜索结果提到韩国监查院批评推进过程），适合作为正反对照 |
| 澳大利亚 TEQSA / E4L | TEQSA https://www.teqsa.gov.au/ ；Evidence for Learning https://evidenceforlearning.org.au/ | TEQSA 本机 curl 失败，WebFetch 200；E4L 200 | TEQSA 偏学术诚信与评估监管；E4L 是澳大利亚的证据平台 | 每月检查 |
| 中国教育部 | 高教司 https://www.moe.gov.cn/s78/A08/ ；基础司 https://www.moe.gov.cn/s78/A06/ ；科技司 https://www.moe.gov.cn/s78/A16/ | 200 | "人工智能+高等教育"应用场景典型案例已公布三批共 80 个（首批 18、第二批 32、第三批 30），见中国教育网络台报道 https://www.edu.cn/xxh/focus/zc/202510/t20251017_2694790.shtml （200） | 教育部通知原文链接本次请求返回 404，以国家高等教育智慧教育平台专题页为准 |
| 国家高等教育智慧教育平台（"人工智能"专题） | https://higher.smartedu.cn/ai/ | 200 | 平台导航含"专题""慕课西部行""教师教研"，并已上线典型案例展示 | 单页应用，内容靠脚本加载，抓取需要渲染或人工浏览 |
| 中国教育新闻网 | http://www.jyb.cn/ | 200 | 《中国教育报》报道的中小学和高校 AI 课堂案例 | 媒体报道属于二手来源，需追溯到学校或原始材料 |
| 中央电化教育馆 | https://www.ncet.edu.cn/ | 200 | 基础教育数字化与 AI 应用 | 每月检查 |
| 北京师范大学智慧学习研究院 | https://sli.bnu.edu.cn/ | 200 | AI 教育研究和报告 | 每月检查 |

**L2 的使用原则：**
- 官方"典型案例"遴选结果通常是**机构自述**，可信度属于第二级（见第 3.2 节），要看它是否给出实施时间、覆盖人数和效果数据。
- EEF、J-PAL、IPA、世界银行、EdTech Hub 这类**独立评估**可信度最高，优先入库。

---

### L3 全球高校教学发展中心（CTL）与公开案例库（最贴近真实课堂设计）

| 高校/中心 | 入口（已核实） | 状态 | 订阅方式 | 说明 |
|---|---|---|---|---|
| Harvard Bok Center：Faculty AI Use Cases | https://bokcenter.harvard.edu/faculty-ai-use-cases | 脚本 403（反爬），搜索结果确认存在 | 人工浏览 | 哈佛教师 AI 使用案例合集 |
| MIT Open Learning：AI use cases in teaching at MIT | https://openlearning.mit.edu/mit-faculty/residential-digital-innovations/ai-use-cases-teaching-mit | 200 | 页面（最后更新 2023-10-11） | 早期案例合集，更新少 |
| MIT Teaching + Learning Lab | https://tll.mit.edu/blog/gen-ai/ ；RSS https://tll.mit.edu/feed/ | 200（RSS 10 条） | **RSS** | 近期有 "An AI-Aware Start to the Semester" 等 |
| Stanford Teaching Commons：AI Teaching Guide | https://teachingcommons.stanford.edu/teaching-guides/artificial-intelligence-teaching-guide | 200 | 页面 | 以指南为主，案例需从中挖掘 |
| UC Berkeley CTL | https://teaching.berkeley.edu/ | 200 | 页面 | — |
| Carnegie Mellon Eberly Center | https://www.cmu.edu/teaching/ | 200 | 页面 | — |
| University of Sydney：Teaching@Sydney | https://educational-innovation.sydney.edu.au/teaching@sydney/ （RSS https://educational-innovation.sydney.edu.au/teaching@sydney/feed/ ） | 200（RSS 30 条） | **RSS** | 已入库的悉尼大学生物课 Cogniti 案例来自此；最新有 "Using AI to support reading comprehension and critical thinking" |
| UCL Teaching & Learning：AI in Education | https://www.ucl.ac.uk/teaching-learning/education-excellence/ai-education | 脚本 403（反爬） | 人工浏览 | — |
| ETH Zurich：AI in Teaching and Learning | https://ethz.ch/en/the-eth-zurich/education/ai-in-education.html | 200 | 页面 | 欧洲大陆代表 |
| NUS CTLT：Teaching Connections | https://blog.nus.edu.sg/teachingconnections/ （RSS https://blog.nus.edu.sg/teachingconnections/feed/ ） | 200（RSS 9 条） | **RSS** | 最新有 "Teaching AI Beyond Computing: Designing MSI5001 for Adult Learners"，**可用于补终身学习** |
| HKU TALIC：GenAI Use Cases Archive | https://talic.hku.hk/genai-use-cases/ （RSS https://talic.hku.hk/feed/ ） | 200（RSS 10 条） | **RSS + 合集页** | 合集页列出大量教师 GenAI 案例，如 AI 评分与反馈、STEM 一年级课程实验等 |
| HKUST CEI | https://cei.hkust.edu.hk/ | 200 | 页面 | — |
| CUHK CLEAR：Generative AI in Education | https://clear.cuhk.edu.hk/web/technology-empowered-teaching/generative-ai-in-education/ | 本机连接失败，WebFetch 500，**未能确认** | — | 搜索结果有此页面，需人工确认 |
| 清华大学"AI 赋能教育教学" | https://www.tsinghua.edu.cn/jyjx/zxjy/AIfnjyjx.htm | 200 | 页面 | 页面称自 2023 年秋季学期起已有 451 门课程开展 AI 赋能教学实践，覆盖 AI 学伴、AI 讲伴、备课助手等十大功能场景；并有学生 AI 成长助手"清小搭"和 AI 素养网站 https://yuketang.tsinghua.edu.cn/ai 。**是中国高校案例的重要入口，但页面是总体介绍，具体课程案例需再向下挖** |

**L3 的特点：**
- 优点：教学设计细节最丰富，常写清课程、人数、作业设计和学生反馈。
- 局限：多数是**教师或学校自述**，效果证据以学生反馈和课程数据为主，缺少对照组。适合作为"设计细节"来源，证据等级一般定为"课堂实践报告"。

---

### L4 全球一线教师与终身学习者社区（发现最快，噪音最大）

| 语区 | 渠道 | 入口 | 本次实测 | 用途与风险 |
|---|---|---|---|---|
| 英文 | One Useful Thing（Ethan Mollick） | https://www.oneusefulthing.org/feed | RSS 200 | 高校课堂 AI 实验讨论，作者本人也做教学实验，但仍属观点与经验，需追溯原始研究 |
| 英文 | Connected Learning（AI in education news and views） | https://connectedlearning.substack.com/feed | RSS 200 | 定期汇总 AI 教育新闻，适合作为"线索聚合器" |
| 英文 | Cult of Pedagogy | https://www.cultofpedagogy.com/feed/ | RSS 200（15 条） | 教师实践博客 |
| 英文 | Inside Higher Ed | https://www.insidehighered.com/rss.xml | RSS 200 | 北美高教新闻，二手来源 |
| 英文 | The Hechinger Report | https://hechingerreport.org/feed/ | RSS 200 | 美国 K12 深度报道，二手来源 |
| 英文 | Education Week | https://www.edweek.org/index.rss | 页面声明此 RSS | 美国 K12 新闻 |
| 英文 | Hacker News | API https://hn.algolia.com/api/v1/search_by_date?query=... | API 200（"AI tutor" 命中 142 条） | 终身学习、自学编程、开发者自制 AI 导师的经验帖多，常混有产品推广（实测最新几条多为 Show HN 产品发布） |
| 英文 | Reddit r/Professors、r/Teachers、r/languagelearning、r/learnprogramming | https://www.reddit.com/r/Professors/ 等 | 网页 200；**.rss 本次返回 404/429，限流严重**，不适合作为稳定自动源 | 一线吐槽和踩坑实录多，**负面案例的好来源**；孤例多，只能进线索池 |
| 英文 | Bluesky | 公共 API public.api.bsky.app | 本次 403 | 暂不可自动获取，需人工 |
| 英文 | X | https://x.com/ | 只读检索 | X 运营暂停期间只做只读检索，不发帖 |
| 英文 | AI for Education | https://aiforeducation.io/ | 200 | 教师 AI 资源，偏工具与培训 |
| 中文 | 知乎 | https://www.zhihu.com/ 、https://zhuanlan.zhihu.com/ | 200 | 高校教师和教研员的实践分享；营销内容多 |
| 中文 | 微信公众号（教研号、学校官微） | 无公开稳定接口 | — | 一线案例多，但难以自动抓取；可作为人工补充或用户转发线索 |
| 中文 | GitHub 开源课程与教材 | https://github.com/trending 等 | 200 | 开源 AI 教学项目（如 AI 互动课堂类项目）可作线索，需找到真实课堂使用记录 |
| 日文 | 教育とICT Online（日经 BP） | https://project.nikkeibp.co.jp/pc/ | 200 | 日本学校 ICT 与生成 AI 实践报道 |
| 德文 | Lehrer-Online | https://www.lehrer-online.de/ | 200 | 德国教师教学资源与 AI 课堂规则、实践 |

**线索池 → 正式案例的二次核查与升级机制：**

1. **入池**：L4 发现的任何内容，先记入线索池，字段包括：标题、链接、发现渠道、日期、国家/地区、学段、视角、一句话描述。线索池与正式库分开存放。
2. **追溯原始出处**：找到当事人（教师、学校、研究者）的原始材料，例如课程页面、学校新闻、论文、公开报告、课件或提示词。只有转述、找不到原始出处的，停在线索池。
3. **升级条件（建议同时满足）**：
   - 有明确的**时间**（学期或日期）、**地点**（学校或机构、国家）、**人员**（授课教师或学习者群体）和**覆盖面**（人数、班级数、课程数）。
   - 说得清 AI 在哪个环节、怎么用，最好有提示词、系统设定或流程。
   - 有效果证据：成绩、使用数据、作品、师生反馈，或独立评估。
   - 有局限或踩坑记录。
   - 通过反软文检查（见 3.2）。
   - 最好有**第二个独立来源**佐证，例如媒体报道之外还有学校官方页面或论文。单一自述只能定为"一线实录"。
4. **降级与淘汰**：
   - 孤例、无法核实身份、只有截图、明显带推广链接或优惠码的，标为"不收录"并写明原因，避免重复核查。
5. **时效**：线索池里超过 90 天仍未升级的，归档。

---

### L5 主动征集与生态共建

1. **GitHub Issue 表单投稿**（仓库目前是私有的，外部人员无法提 Issue，所以需要配合下面第 2 种方式）
   - 用 GitHub Issue Forms（YAML 表单）定义必填字段，语法文档：https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-githubs-form-schema （200）。
   - 建议字段：
     - 案例名称
     - 学段、学科
     - 国家/地区、学校或机构
     - 实施时间
     - 参与人员与覆盖人数
     - 教/学视角与具体环节
     - AI 工具与具体用法（含提示词或系统设定）
     - 教学设计
     - 效果与证据
     - **遇到的问题、失败或放弃的原因**
     - 原始材料链接
     - 是否同意署名
     - 与厂商的利益关系声明
2. **轻量 Web 表单**：用 Notion 表单、问卷星或金数据，适合中国教师和学生，也适合仓库私有期间对外征集。收集后由维护流程导入线索池。
3. **面向学生征集"学"的视角**：用户的学生本身就是潜在贡献者。可以请课程学生提交"我如何用 AI 学习"的复盘，要求写清时间跨度、用法、效果和踩坑。
4. **与教学发展中心、学术社群合作**：例如请高校教师发展中心转发征集启事。合作属于对外联系，**需要用户本人决定并同意后才进行**。
5. **署名与致谢机制**：
   - 案例卡注明贡献者（可匿名）。
   - 仓库设 CONTRIBUTORS 或致谢页。
   - 定期发布"本月新增案例"并致谢。
6. **鼓励提交失败案例**：
   - 征集说明里明确写"失败、无效、弃用的案例同样有价值"。
   - 单独设立"反面与中性结果"栏目。
   - 对如实报告局限的案例，在致谢中特别说明。这样能降低报喜不报忧的倾向。
7. **投稿审核**：所有投稿先进线索池，按 3.2 的 SOP 审核，投稿人的自述不能直接作为效果证据。

---

## 3. 保证"可靠"且"广泛"的运作机制

### 3.1 防盲区配额机制

每月统计一次覆盖情况，低于目标的维度在下月优先补采。建议的初始目标（可按实际调整）：

| 维度 | 建议目标 | 现状（13 条，v2） |
|---|---|---|
| 学段 | K12、高校、终身学习各不少于 25% | K12 4、高校 6、终身学习 3，终身学习略低于 25% |
| 视角 | "教"不少于 25%，"学"不少于 25% | 教 1、学 6、教与学 6，"教"明显偏少 |
| 地区 | 中国（含港澳台）不少于 20%；日本、韩国合计不少于 10%；欧洲大陆不少于 10%；全球南方（拉美、非洲、南亚、东南亚其他国家）不少于 15%；北美不超过 30% | 中国 2（约 15%）、欧洲大陆 2（德国、荷兰）、全球南方 1（尼日利亚）、北美 3；日本、韩国、拉美为 0 |
| 结果方向 | 负向或中性结果不少于 20% | 已有负向或混合结果案例，如土耳其"无护栏"实验撤掉 AI 后考试成绩下降、Code in Place 课程参与下降、Aila 使用率下降 |
| 证据等级 | RCT 或准实验/对照评估不少于 30% | RCT 7 条、准实验或对照评估 1 条，证据强度整体较高 |
| 学科 | 避免集中在计算机和语言，兼顾数学、科学、人文、医学、职业教育 | 已覆盖物理、生物、数学、医学、语言、编程、小学全科；人文社科和职业教育仍少 |

**专门追踪负向和中性结果：**
- 检索词：harm、detrimental、over-reliance、dependency、cognitive offloading、metacognitive laziness、no significant difference、abandon、discontinued、mixed views。
- 已知的重要例子：
  - 土耳其高中数学"无护栏"生成式 AI 实验（PNAS）。
  - OECD《Digital Education Outlook 2026》关于元认知惰性的论述。
  - EEF Aila 试验中使用率下降、教师评价不一。
- 厂商弃用或政策反复的情况，例如韩国 AI 数字教科书的争议，也值得作为案例背景追踪。

### 3.2 四级信源可信度与反软文审核 SOP

| 等级 | 信源类型 | 例子 | 入库处理 |
|---|---|---|---|
| S1 独立第三方实证 | 独立研究机构、第三方评估、同行评审 RCT 或准实验 | EEF 对 Aila 的 RCT、J-PAL/IPA 评估、世界银行尼日利亚 Edo 州研究、同行评审期刊论文 | 优先入库，证据等级可定为"对照实验"或"机构评估" |
| S2 高校/教师/政府自述 | 学校 CTL 案例、教师博客、教育部典型案例遴选 | Teaching@Sydney、HKU TALIC、教育部典型案例、MEXT 试点校报告 | 可入库，需核对是否有时间、人数、数据；证据等级一般为"课堂实践报告"或"机构评估" |
| S3 厂商资助或厂商合作评估 | 厂商出资、厂商参与实施的评估，或厂商博客发布的 RCT | 例如 Google DeepMind 发布的塞拉利昂 Gemini 引导式学习 RCT（自称预注册，与 Fab AI 合作、塞拉利昂教育部支持） | 可以入库，但**必须标注"厂商参与/资助"**，并尽量找独立论文或预注册记录核对 |
| S4 厂商自吹 | 厂商官网宣传、软文、带购买链接的"案例" | 产品宣传稿、营销号文章 | **原则上排除**；只能作为线索，去找 S1–S3 来源 |

**硬性排除红线：**
1. 没有真实实施场景，只有功能介绍或设想。
2. 找不到原始出处，只有二手转述。
3. 没有任何效果或使用证据。
4. 厂商宣传稿，且没有独立或学校方面的佐证。
5. 数据无法与原始出处对应，或前后矛盾。
6. 论文已被撤稿（OpenAlex 有 is_retracted 字段，可自动检查）。

**交叉验证清单（每条案例入库前过一遍）：**
- [ ] 时间：实施学期或日期是否明确？
- [ ] 地点：学校、机构、国家是否明确？
- [ ] 人员：谁实施、谁参与？
- [ ] 覆盖面：人数、班级数、学校数？
- [ ] 做法：AI 介入环节、工具、提示词或系统设定、师生配套动作？
- [ ] 效果：数据或证据是否来自原文？是否有对照组或前后测？
- [ ] 局限：是否记录了问题、失败或负面反馈？
- [ ] 利益关系：作者或发布方是否与工具厂商有关？
- [ ] 第二来源：是否有独立来源佐证？
- [ ] 链接：原始链接是否可访问？是否存档（如存 PDF 或截图）？

### 3.3 低成本自动化采集流水线

结合用户已有条件：GitHub、Notion、PaperDaily、阿里云百炼 DashScope/Qwen token 套餐（命令 qwen-llm）、Grok Bot 定时 Routine。

**注意：用户私有仓库的 GitHub Actions 因额度用完，从 12 月 20 日起无法启动。** 所以流水线不宜依赖私有仓库的 Actions 定时任务，建议由 Grok Bot Routine 在共享电脑上直接运行脚本，或等额度恢复后再迁移。

```
[每日] 增量抓取（脚本，零 Bot 用量）
  ├─ 期刊 RSS：C&E、C&E:AI、BJET、L&I
  ├─ arXiv cs.CY / cs.HC RSS
  ├─ EdArXiv OSF API
  ├─ OpenAlex：按 2.1.3 的几组 title.search 查询，只取最近 2 天
  ├─ ERIC API
  ├─ PaperDaily：主题 T14414 最近论文
  └─ 机构博客 RSS：Jisc AI 中心、Teaching@Sydney、NUS Teaching Connections、HKU TALIC、MIT TLL、EdTech Hub、OECD 博客、Leading DX School
        │
        ▼
[每日] 规则粗筛（脚本）
  关键词命中（技术词 ∩ 场景词）→ 去重（DOI / URL / 标题相似度）→ 排除 review、撤稿、纯 benchmark
        │
        ▼
[每日] Qwen 批量初筛打分（qwen-llm -m fast --json --batch）
  对每条输出：
    is_real_case（是否真实课堂或学习者场景）
    has_time / has_place / has_people / has_scale
    has_method（AI 具体用法）
    has_outcome_evidence（效果证据）
    has_limitations
    stage / perspective / country / subject
    outcome_direction（正向 / 中性 / 负向 / 混合）
    source_tier（S1–S4）
    score（0–100）与理由
        │
        ▼
[每日] 写入「候选线索池」（JSONL 或 Notion 单独数据库）
        │
[每周] Bot 只读线索池的高分条目（例如 score ≥ 70）摘要清单
  → 按覆盖配额挑选 → 打开原始出处深度核查 → 写成案例卡 → 校验 → 同步 GitHub + Notion
        │
[每月] 覆盖度盘点（地区、学段、视角、结果方向、证据等级）
  → 针对缺口做定向补采（例如定向抓 MEXT 试点校报告、教育部典型案例、全球南方评估）
  → 渠道健康检查（RSS 是否失效、是否 403）
```

**Qwen 初筛提示词要点：**
- 明确告诉模型："只有真实课堂或真实学习者使用 AI 的记录才算案例；模型跑分、工具清单、观点文章、宣传稿一律判否"。
- 要求引用原文片段作为判断依据，便于人工复核。
- 输出必须是 JSON，脚本负责校验字段。

**成本控制：**
- 抓取、去重、规则粗筛都由脚本完成，不消耗 Bot 用量。
- Qwen 用 fast 档批量处理标题和摘要，只有进入深核阶段才读全文。
- Bot 每周只看一份压缩后的候选清单（每条一两行），不读原始抓取结果和长日志。
- 日志（HTTP 响应、PDF 全文）落盘，不进入 Bot 上下文。

---

## 4. 最值得立刻落地的高价值渠道（已核实）

| # | 渠道 | 已核实入口 | 层级 | 推荐理由 |
|---|---|---|---|---|
| 1 | OpenAlex API | https://api.openalex.org/works | L1 | 一个接口覆盖期刊、会议、预印本，可按标题、主题、机构国家过滤，支持全球南方与负向结果定向检索 |
| 2 | PaperDaily 主题 T14414 | user-paperdaily 连接器 | L1 | 用户自有，每日增量，含大量非英语论文；配合引用滚雪球 |
| 3 | Computers & Education RSS | https://rss.sciencedirect.com/publication/science/03601315 | L1 | 顶刊最新文章 |
| 4 | C&E: Artificial Intelligence RSS | https://rss.sciencedirect.com/publication/science/2666920X | L1 | AI 教育开放获取专刊 |
| 5 | BJET RSS | https://bera-journals.onlinelibrary.wiley.com/feed/14678535/most-recent | L1 | 顶刊，含随机实验 |
| 6 | arXiv cs.CY + cs.HC RSS | https://rss.arxiv.org/rss/cs.CY+cs.HC | L1 | 最新预印本 |
| 7 | EdArXiv OSF API | https://api.osf.io/v2/preprints/?filter[provider]=edarxiv&sort=-date_published | L1 | 教育学预印本，含非英语 |
| 8 | ERIC API | https://api.ies.ed.gov/eric/?search=generative%20artificial%20intelligence%20classroom&rows=3 | L1/L2 | 教育文献与灰色文献 |
| 9 | Jisc 国家 AI 中心 RSS | https://nationalcentreforai.jiscinvolve.org/wp/feed/ | L2 | 英国高校 AI 试点与院校案例，更新频繁 |
| 10 | EEF | https://educationendowmentfoundation.org.uk/news | L2 | 独立 RCT，K12 高质量证据 |
| 11 | J-PAL PAIE / IPA P4T-Ed | https://www.povertyactionlab.org/initiative/project-ai-evidence-paie ；https://poverty-action.org/p4t-ed | L2 | 全球南方 AI 教育随机评估 |
| 12 | 世界银行尼日利亚 Edo 州生成式 AI 辅导 | https://blogs.worldbank.org/en/developmenttalk/addressing-the-learning-crisis-with-generative-ai--lessons-from- | L2 | 全球南方 K12 实证案例，可直接作为候选 |
| 13 | 日本 MEXT 生成 AI 试点校 | https://leadingdxschool.mext.go.jp/r05/ai_school/ ；实证研究事业成果 https://www.mext.go.jp/a_menu/shotou/zyouhou/detail/1416148_00009.htm | L2 | 日本 K12 各校最终报告 |
| 14 | 中国教育部"人工智能+高等教育"典型案例（经国家高等教育智慧教育平台） | https://higher.smartedu.cn/ai/ ；报道 https://www.edu.cn/xxh/focus/zc/202510/t20251017_2694790.shtml | L2 | 三批共 80 个中国高校案例 |
| 15 | 高校教学中心 RSS 组合 | Teaching@Sydney https://educational-innovation.sydney.edu.au/teaching@sydney/feed/ ；NUS https://blog.nus.edu.sg/teachingconnections/feed/ ；HKU TALIC https://talic.hku.hk/feed/ 与合集 https://talic.hku.hk/genai-use-cases/ ；MIT TLL https://tll.mit.edu/feed/ | L3 | 真实课堂设计细节 |
| 16 | 清华大学 AI 赋能教育教学 | https://www.tsinghua.edu.cn/jyjx/zxjy/AIfnjyjx.htm | L3 | 中国高校 AI 教学入口 |
| 17 | EdTech Hub RSS | https://edtechhub.org/feed/ | L2 | 低收入和中等收入国家教育科技证据 |
| 18 | OECD 教育博客 RSS | https://oecdedutoday.com/feed/ | L2 | OECD 教育报告动态（OECD 官网对脚本 403） |

---

## 5. 实操路线图

**第 1 周：搭采集底座**
1. 建一个独立的工作目录（不放在案例库仓库内，或等仓库维护流程决定），写抓取脚本：拉取上表中所有 RSS/API，按 DOI/URL 去重，保存为 JSONL。
2. 先跑一次 30 天回溯，估计每天的候选量。
3. 写 Qwen 初筛提示词，用首批 6 条已入库案例和若干已知的非案例（工具清单、宣传稿）做测试，检查判断是否准确。

**第 2 周：建线索池与审核规则**
1. 建线索池（本地 JSONL，或 Notion 单独建一个"候选线索"数据库，与正式库分开）。
2. 把 3.2 的信源分级和交叉验证清单写成审核说明。
3. 把 3.1 的覆盖配额做成每月统计表。

**第 3–4 周：定向补盲区**
1. 中国：教育部三批"人工智能+高等教育"典型案例（80 个）、清华 AI 赋能教学页面，逐个回到学校原始材料核实。
2. 日本：MEXT 生成 AI 试点校最终报告。
3. 韩国：KERIS 研究报告。
4. 全球南方：世界银行尼日利亚 Edo 州、J-PAL/IPA 评估、DeepMind 塞拉利昂 RCT（标注厂商参与）。
5. 负向结果：OpenAlex 负向检索组、PNAS 土耳其实验、OECD 2026 关于元认知惰性的论述。
6. 终身学习：NUS 成人学习者案例、语言自学者研究、HN 与 Reddit 的自学复盘（只作线索）。

**长期：例行化**
- 每日：脚本抓取 + Qwen 初筛，写入线索池。
- 每周：Bot 审阅高分候选，深核后入库并同步 GitHub 与 Notion。
- 每月：覆盖度盘点、渠道健康检查、缺口定向补采。
- 投稿：先用轻量表单征集（仓库私有期间），仓库公开后再加 GitHub Issue 表单。

---

## 6. 核实记录与访问限制

| 链接 | 结果 |
|---|---|
| https://www.oecd.org/en/... | 脚本 403（Cloudflare），改用 https://oecdedutoday.com/ |
| https://bokcenter.harvard.edu/faculty-ai-use-cases | 脚本 403 |
| https://www.ucl.ac.uk/teaching-learning/education-excellence/ai-education | 脚本 403 |
| https://dl.acm.org/ 、Wiley 期刊页、ScienceDirect 期刊页 | 脚本 403，改用 RSS 或 OpenAlex |
| https://ssrn.com/ | 脚本 403 "Content Blocked"，改经 OpenAlex |
| https://api.semanticscholar.org/ | 无 key 429 |
| https://www.reddit.com/r/*/.rss | 404/429，限流 |
| https://public.api.bsky.app/ | 403 |
| https://clear.cuhk.edu.hk/ | 本机连接失败，WebFetch 500，未确认 |
| https://www.iesalc.unesco.org/ | 本机连接失败或 500，未确认 |
| https://www.teqsa.gov.au/ | 本机 curl 失败，WebFetch 200 |
| https://www.moe.gov.cn/s78/A08/tongzhi/202411/t20241118_1163542.html | 404（第二批典型案例通知原文），改以智慧高教平台和 edu.cn 报道为准 |
| https://digitalpromise.org/feed/ | 仅 1 条占位内容，不可用 |
| https://www.moe.gov.cn/srcsite/A08/ 等 /srcsite/ 路径 | 返回"信息提示"页，正确路径是 /s78/Axx/ |
