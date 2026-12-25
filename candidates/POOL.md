# 候选线索池（POOL）

- 更新日期：2026-12-25（新加坡时间）
- 线索池总数：135；已精判且未淘汰：85；≥75 分：42
- 最近一次运行：抓取 585 条 → 规则粗筛 443 → 去重后 411 → 排除已入库 0 → 候选 411；源成功 16/16；输出 candidates/raw/2026-12-25.jsonl ｜ Qwen 初筛：送第一级 70 → 通过 46 → 第二级打分 46，≥75 分 17；token 合计 50196（第一级 10333，第二级 39863）
- 最近一次 Qwen token：合计 50196（第一级 10333，第二级 39863，思考 token 0）
- 线索池不等于正式案例：任何候选都要回到原始出处核实时间、地点、人员、覆盖面、做法、效果与局限后，才能写成案例卡。

## 覆盖配额缺口（对照已入库正式案例）

正式案例共 19 条。

| 维度 | 现有条数 | 现有占比 | 目标 | 状态 | ≥75 分候选中匹配数 |
|---|---|---|---|---|---|
| 学段 K12 | 5 | 26% | ≥25% | 达标 | 12 |
| 学段 高校 | 11 | 58% | ≥25% | 达标 | 28 |
| 学段 终身学习 | 3 | 16% | ≥25% | 缺口 | 2 |
| 视角 教 | 5 | 26% | ≥25% | 达标 | 4 |
| 视角 学 | 7 | 37% | ≥25% | 达标 | 23 |
| 地区 中国（含港澳台） | 3 | 16% | ≥20% | 缺口 | 11 |
| 地区 日本/韩国 | 2 | 10% | ≥10% | 达标 | 1 |
| 地区 欧洲大陆 | 3 | 16% | ≥10% | 达标 | 7 |
| 地区 全球南方 | 4 | 21% | ≥15% | 达标 | 11 |
| 地区 拉美 | 1 | 5% | — | — | 1 |
| 地区 北美 | 3 | 16% | ≤30% | 达标 | 1 |
| 结果方向 负向或中性/混合 | 6 | 32% | ≥20% | 达标 | 11 |
| 证据 对照评估（RCT/准实验） | 12 | 63% | ≥30% | 达标 | 0 |
| 实施者 普通任课教师 | 4 | 21% | ≥30% | 缺口 | 10 |
| 原始资料 非英语 | 0 | 0% | ≥15% | 缺口 | 1 |
| 证据 撤掉 AI 后测过 | 7 | 37% | — | — | 0 |
| 学科 医学与健康（单一学科上限） | 3 | 16% | ≤30% | 达标 | 0 |
| 学科 教师教育（单一学科上限） | 3 | 16% | ≤30% | 达标 | 2 |
| 学科 数学（单一学科上限） | 1 | 5% | ≤30% | 达标 | 1 |
| 学科 社会科学与经管（单一学科上限） | 1 | 5% | ≤30% | 达标 | 2 |
| 学科 自然科学（单一学科上限） | 2 | 10% | ≤30% | 达标 | 1 |
| 学科 计算机与编程（单一学科上限） | 3 | 16% | ≤30% | 达标 | 2 |
| 学科 语言与读写（单一学科上限） | 2 | 10% | ≤30% | 达标 | 5 |
| 学科 跨学科或通用（单一学科上限） | 4 | 21% | ≤30% | 达标 | 3 |

**优先补采方向**：原始资料 非英语（缺口，差 15 个百分点）；学段 终身学习（缺口，差 9 个百分点）；实施者 普通任课教师（缺口，差 9 个百分点）；地区 中国（含港澳台）（缺口，差 4 个百分点）

## 高分候选（按分数降序）

“启发分”是 Qwen 对教学设计启发价值的打分（0–100）；“证据”是按 SCHEMA.md §5 同一规则从摘要估算的证据强度（0–5，摘要信息不全时偏低）；“期刊”标 ⚠ 表示 OpenAlex 显示该期刊不在 DOAJ、核心名单或任何国家期刊名单中，深核前请先确认期刊可靠。

| # | 启发分 | 证据 | 期刊 | 标题 | 学段 | 视角 | 国家/地区 | 实施者 | 结果方向 | 信源等级 | 来源渠道 | 审核状态 | 链接 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 92 | 4 | 已收录 | A structured generative AI-assisted instructional package and delayed transfer in university L2 argumentative writing: a classroom-based quasi-experimental study | 高校 | 教与学 | 中国 | 研究团队设计、教师实施 | 正向 | S1 | OpenAlex API | 待核实 | https://doi.org/10.3389/fpsyg.2026.2038588 |
| 2 | 90 | — | 已收录 | Reduction in cognitive load mediates effect of help from GenAI Chatbot: evidence from a randomized trial | 高校 | 学 | 美国 | — | 正向 | S1 | OpenAlex API | 待核实 | https://doi.org/10.1007/s40692-026-00415-z |
| 3 | 90 | — | 已收录 | GENERATIVE AI AND 3D MODELLING-BASED STEM EDUCATION: EFFECTS ON PRIMARY SCHOOL STUDENTS’ GEOMETRY ACHIEVEMENT, COMPUTATIONAL THINKING SKILLS, AND ATTITUDES TOWARDS STEM | K12 | 教与学 | 土耳其 | — | 正向 | S1 | OpenAlex API | 待核实 | https://doi.org/10.33225/jbse/26.25.1087 |
| 4 | 88 | — | 已收录 | Effects of an interactive video and GenAI-supported flipped classroom in history and philosophy of science on pre-service physics teachers’ attitudes, achievement, and general self-regulation | 高校 | 教与学 | 土耳其 | — | 正向 | S1 | OpenAlex API | 待核实 | https://doi.org/10.1007/s44217-026-02582-8 |
| 5 | 88 | — | 已收录 | Integrating large language models into task-based language teaching: an experimental study on university EFL learners’ oral proficiency, flow, and peace of mind | 高校 | 学 | 中国（作者机构） | — | 正向 | S1 | OpenAlex API | 待核实 | https://doi.org/10.1080/17501229.2026.2776578 |
| 6 | 88 | — | ⚠ | Artificial intelligence-supported adaptive learning and students’ academic achievement in Islamic Studies: Evidence from senior secondary schools in Katsina State, Nigeria | K12 | 学 | 尼日利亚 | — | 正向 | S1 | OpenAlex API | 待核实 | https://doi.org/10.64726/1mfg0w12 |
| 7 | 88 | 5 | — | Assessing the effectiveness of AI-PKT pedagogy in logistics statistics education: An experimental study | 高校 | 教与学 | 未知 | 研究者兼任课教师 | 正向 | S1 | PaperDaily 主题 T14414（本地 CLI，只读列表，不调用问答） | 待核实 | https://doi.org/10.14742/ajet.10910 |
| 8 | 88 | — | 已收录 | Emotion Regulation in Generative AI-Assisted Second Language Writing: A Quasi-Experimental Study of Vietnamese EFL University Students | 高校 | 学 | 越南 | — | 正向 | S1 | OpenAlex API | 待核实 | https://doi.org/10.24093/awej/vs.4 |
| 9 | 88 | 4 | — | Adaptive Large Language Model Scaffolding Supports Online Programming Education through Learning Analytics and Knowledge Tracing | 高校 | 教与学 | 未知 | 学校或机构团队 | 混合 | S1 | ERIC API | 待核实 | https://eric.ed.gov/?id=EJ1520445 |
| 10 | 86 | — | 已收录 | Supporting Students’ Question Posing and Critical Reading: Two Classroom Studies of Generative AI Feedback in Critical Thinking Education | 高校 | 学 | 中国 | — | 正向 | S1 | OpenAlex API | 待核实 | https://doi.org/10.3390/jintelligence14120344 |
| 11 | 86 | 0 | 已收录 | Integrating Generative AI Scaffolding into the Teaching–Learning Cycle: A Case Study of Argumentative Writing in an Indonesian Junior High School | K12 | 教与学 | 印度尼西亚 | 任课教师 | 正向 | S1 | OpenAlex API | 待核实 | https://doi.org/10.58421/gehu.v5i6.2524 |
| 12 | 85 | — | 已收录 | Navigating the AI Revolution: Evaluating the Impact of Large Language Models on Legal Translation Teaching and Learning | 高校 | 教与学 | 中国 | — | 混合 | S1 | OpenAlex API | 待核实 | https://doi.org/10.17398/2340-2784.52.39 |
| 13 | 85 | — | 已收录 | Associations of ChatGPT-assisted writing instruction with english writing performance, motivation, and anxiety among Chinese vocational college students: a nonequivalent control group study | 高校 | 学 | 中国 | — | 混合 | S1 | OpenAlex API | 待核实 | https://doi.org/10.1038/s41598-026-82313-z |
| 14 | 85 | — | 已收录 | Artificial Intelligence-Simulated Chemical, Biological, Radiological, Nuclear, and Explosive Training for Prehospital Emergency Teams: A Single-Group Pre-Post Quasi-Experimental Innovation Report | 终身学习 | 学 | 伊朗（作者机构） | — | 正向 | S1 | OpenAlex API | 待核实 | https://doi.org/10.1017/s1049023x26109248 |
| 15 | 85 | — | 已收录 | A mixed-effects modeling analysis on the role of multimodal GenAI-based instruction on EFL learners’ reading comprehension, reading motivation, and reading anxiety | 高校 | 学 | 中国 | — | 正向 | S1 | OpenAlex API | 待核实 | https://doi.org/10.1080/17501229.2026.2778774 |
| 16 | 85 | — | 已收录 | Index-Specific Gains in EFL Spoken Performance: Empirical Evidence From Short-Term AI Chatbot Intervention Among Chinese Learners | 高校 | 学 | 中国 | — | 正向 | S1 | OpenAlex API | 待核实 | https://doi.org/10.1177/13621688261511408 |
| 17 | 85 | — | 已收录 | Effects of ChatGPT generated resistance training on physical fitness in 11–12-year-old children: A randomized controlled trial | K12 | 教 | 土耳其 | — | 混合 | S1 | OpenAlex API | 待核实 | https://doi.org/10.1080/02640414.2026.2775744 |
| 18 | 85 | — | ⚠ | فاعلية توظيف ChatGPT في إعداد أسئلة تعليمية متدرجة لتنمية المشاركة الصفية لدى طالبات الصف الثالث الابتدائي في مادة لغتي | K12 | 教 | 沙特阿拉伯 | — | 正向 | S1 | OpenAlex API | 待核实 | https://doi.org/10.56989/csjep.v2i4.107 |
| 19 | 85 | 3 | — | Leveraging Network Analytics to Examine the Impact of Generative Artificial Intelligence-Assisted Feedback on Inquiry-Based Discussion | 高校 | 学 | 中国 | 任课教师 | 混合 | S1 | ERIC API | 待核实 | https://eric.ed.gov/?id=EJ1496970 |
| 20 | 82 | 3 | 已收录 | Exploring academic achievement and learning motivation in LLM-supported project-based learning: a quasi-experimental study | 高校 | 教与学 | 中国 | 任课教师 | 正向 | S1 | OpenAlex API | 待核实 | https://doi.org/10.3389/fcomp.2026.1974501 |
| 21 | 82 | — | 已收录 | AI-supported virtual scenarios in tourism education: a quasi-experimental study of students’ adaptation to artificial ıntelligence and foreign language engagement | 高校 | 学 | 土耳其 | — | 正向 | S1 | OpenAlex API | 待核实 | https://doi.org/10.1108/jhtt-07-2026-0958 |
| 22 | 82 | — | 已收录 | Changing attitudes toward AI but not problematic digital device use: a quasi-experimental evaluation of an online digital self-regulation programme with a generative AI component for preservice early childhood teachers | 高校 | 学 | 土耳其（作者机构） | — | 混合 | S1 | OpenAlex API | 待核实 | https://doi.org/10.1080/10494820.2026.2774927 |
| 23 | 82 | — | ⚠ | Effects of Guided Generative AI Use on Translation Quality and Translation Self-Efficacy Among Education Students Majoring in Filipino | 高校 | 学 | 菲律宾 | — | 正向 | S1 | OpenAlex API | 待核实 | https://doi.org/10.69569/jip.2026.559 |
| 24 | 82 | — | ⚠ | A Five-Lesson Locally Deployed Generative Artificial Intelligence Module for Low-Resource High School Digital Media Education: A Single-Group Pilot Study in a Mixed-Enrollment School | K12 | 教与学 | 中国 | — | 正向 | S1 | OpenAlex API | 待核实 | https://doi.org/10.25082/amler.2026.02.009 |
| 25 | 82 | — | 已收录 | How EFL Students Evaluate and Adapt ChatGPT Suggestions in Argumentative Writing: A Case Study | 高校 | 学 | 印度尼西亚 | — | 正向 | S1 | OpenAlex API | 待核实 | https://doi.org/10.23887/jpbi.v14i3.122240 |
| 26 | 82 | 3 | — | The Effects of Artificial Intelligence-Based Dynamic Written Corrective Feedback on Second Language Writing and User Sentiment | 高校 | 学 | 未知 | 研究团队设计、教师实施 | 混合 | S1 | ERIC API | 待核实 | https://eric.ed.gov/?id=EJ1525279 |
| 27 | 82 | 3 | — | Exploring the Impact of ChatGPT on College Students' Mathematical Creativity: A Quasi-Experimental Study | 高校 | 学 | 未知 | 研究者兼任课教师 | 混合 | S2 | ERIC API | 待核实 | https://eric.ed.gov/?id=EJ1523607 |
| 28 | 82 | 0 | — | Generative AI in Teacher Education: Applying OER-Enabled Pedagogy | 高校 | 教与学 | 孟加拉国 | 任课教师 | 正向 | S2 | ERIC API | 待核实 | https://eric.ed.gov/?id=EJ1516617 |
| 29 | 80 | — | 已收录 | ChatGPT-Assisted versus Traditional Instruction: Short-Term Arabic Vocabulary Achievement in an Islamic Boarding School | K12 | 学 | 印度尼西亚 | — | 正向 | S2 | OpenAlex API | 待核实 | https://doi.org/10.23971/altarib.v14i2.12710 |
| 30 | 80 | — | 已收录 | Beyond role‐play: A data‐grounded cognitive LLM simulation to enhance teacher self‐efficacy in collaborative learning design | 终身学习 | 教 | 日本 | — | 正向 | S1 | OpenAlex API | 待核实 | https://doi.org/10.1111/bjet.70105 |
| 31 | 78 | 3 | 已收录 | The Effect of ChatGPT-Assisted Project-Based Storytelling on EFL Students’ Speaking Skills and Collaborative Competence | K12 | 学 | 印度尼西亚 | 任课教师 | 正向 | S1 | OpenAlex API | 待核实 | https://doi.org/10.36312/jolls.v6i4.6958 |
| 32 | 78 | 0 | 已收录 | Generative AI as a Metacognitive Coach: Multi-Case Evidence of Transforming Learner Autonomy in Higher Education | 高校 | 学 | 印度 | 任课教师 | 正向 | S2 | OpenAlex API | 待核实 | https://doi.org/10.4018/979-8-3373-9459-6.ch004 |
| 33 | 78 | 2 | — | Generative Artificial Intelligence (GenAI) Meets Assessment: Experimental Insights into Teacher Candidates' Attitudes and Acceptance | 高校 | 教与学 | 未知 | 研究者兼任课教师 | 正向 | S1 | ERIC API | 待核实 | https://eric.ed.gov/?id=EJ1494399 |
| 34 | 75 | — | 已收录 | Generative AI-supported instruction and higher-order thinking dispositions in teacher education: a mixed-methods quasi-experimental study | 高校 | 教与学 | 土耳其 | — | 负向或中性 | S1 | OpenAlex API | 待核实 | https://doi.org/10.1057/s41599-026-10000-5 |
| 35 | 75 | — | 已收录 | Effectiveness of AI Writing Tools on English Academic Writing: An Action Research | K12 | 学 | 不丹 | — | 正向 | S2 | PaperDaily 主题 T14414（本地 CLI，只读列表，不调用问答） | 待核实 | https://doi.org/10.71176/edup/20086 |
| 36 | 75 | — | 已收录 | Beyond the Rural AI Divide: An Ecological Account of Chinese EFL Teacher Agency in GenAI Integration | K12 | 教 | 中国 | — | 混合 | S1 | OpenAlex API | 待核实 | https://doi.org/10.1111/ijal.70457 |
| 37 | 75 | — | 已收录 | Strategic GenAI Use and Dependency Risk: Mapping Learner–AI Configurations in Higher Education | 高校 | 学 | 墨西哥 | — | 未披露 | S1 | OpenAlex API | 待核实 | https://doi.org/10.3390/educsci16122159 |
| 38 | 75 | — | 已收录 | Reform of Teaching Mode for Environmental Design Courses Empowered by Generative AI: A Case Study of the 3D Spatial Design Course | 高校 | 教与学 | 中国 | — | 正向 | S1 | OpenAlex API | 待核实 | https://doi.org/10.2991/978-94-6239-849-8_65 |
| 39 | 75 | 2 | — | Critical AI Literacy, Learner Agency, and Student Wellbeing: A Pre–Post Study of a Scaffolded AI Intervention Among South Asian Tourism Students in Transnational Higher Education in Denmark | 高校 | 教与学 | 丹麦 | 研究者兼任课教师 | 正向 | S2 | PaperDaily 主题 T14414（本地 CLI，只读列表，不调用问答） | 待核实 | https://doi.org/10.84213/z996qf |
| 40 | 75 | 0 | 已收录 | When ChatGPT Encounters Chemistry-Related Misinformation: Exploring Student Responses to AI-Generated Explanations | 高校 | 学 | 印度尼西亚 | 研究者兼任课教师 | 混合 | S1 | OpenAlex API | 待核实 | https://doi.org/10.1021/acs.jchemed.5c01411 |

### 高分候选一句话摘要

1. **92** A structured generative AI-assisted instructional package and delayed transfer in university L2 argumentative writing: a classroom-based quasi-experimental study — 中国大学L2写作研究，对比结构化GenAI包、无结构使用及传统教学。发现结构化指导显著提升延迟迁移能力并减少盲目采纳，为设计有效AI写作课程提供高价值实证依据。（摘要中提及：时间、地点、规模、做法、效果、局限）
2. **90** Reduction in cognitive load mediates effect of help from GenAI Chatbot: evidence from a randomized trial — 美国大学统计学阅读RCT研究。证明GenAI聊天机器人通过降低外在认知负荷显著提升阅读理解，且不阻碍词汇习得，机制解释清晰。（摘要中提及：时间、地点、规模、做法、效果）
3. **90** GENERATIVE AI AND 3D MODELLING-BASED STEM EDUCATION: EFFECTS ON PRIMARY SCHOOL STUDENTS’ GEOMETRY ACHIEVEMENT, COMPUTATIONAL THINKING SKILLS, AND ATTITUDES TOWARDS STEM — 土耳其小学STEM教学准实验，结合ChatGPT与Tinkercad显著提升几何成绩、计算思维及态度，有对照组和量化数据，证据确凿。（摘要中提及：地点、规模、做法、效果）
4. **88** Effects of an interactive video and GenAI-supported flipped classroom in history and philosophy of science on pre-service physics teachers’ attitudes, achievement, and general self-regulation — 土耳其Hacettepe大学职前物理教师教育研究。结合交互式视频和GenAI反馈的翻转课堂，显著提升态度、成绩和自我调节能力，但也指出技术访问挑战。（摘要中提及：时间、地点、规模、做法、效果、局限）
5. **88** Integrating large language models into task-based language teaching: an experimental study on university EFL learners’ oral proficiency, flow, and peace of mind — 大学EFL口语教学中整合LLM的任务型教学实验。随机对照显示显著提升口语流利度、心流体验及心理安宁，量化证据充分。（摘要中提及：时间、地点、规模、做法、效果）
6. **88** Artificial intelligence-supported adaptive learning and students’ academic achievement in Islamic Studies: Evidence from senior secondary schools in Katsina State, Nigeria — 尼日利亚高中伊斯兰研究课采用自适应AI平台。设有对照组的准实验，ANCOVA分析证实AI组成绩显著优于传统教学，是高价值的量化实证案例。（摘要中提及：地点、规模、做法、效果）
7. **88** Assessing the effectiveness of AI-PKT pedagogy in logistics statistics education: An experimental study — 提出并验证了“AI-PKT”教学法（问题-知识-工具层级框架）。在物流统计课程中通过RCT对比，展示了如何通过结构化流程平衡AI效率与过度依赖风险，为教师设计高阶思维培养的教学架构提供极佳范式。（摘要中提及：规模、做法、效果）
8. **88** Emotion Regulation in Generative AI-Assisted Second Language Writing: A Quasi-Experimental Study of Vietnamese EFL University Students — 越南某大学153名学生参与8周准实验，AI辅助写作组成绩显著高于对照组，且情绪调节在AI投入与写作发展间起部分中介作用。（摘要中提及：时间、地点、规模、做法、效果、局限）
9. **88** Adaptive Large Language Model Scaffolding Supports Online Programming Education through Learning Analytics and Knowledge Tracing — 在线编程课中结合知识追踪的LLM自适应脚手架，虽未显著提升成绩，但增强了形成性练习和感知支持。提供了教师主导的护栏设计与效果量化证据。（摘要中提及：地点、规模、做法、效果、局限）
10. **86** Supporting Students’ Question Posing and Critical Reading: Two Classroom Studies of Generative AI Feedback in Critical Thinking Education — 华中科技大学两项课堂研究（共236名本科生）对比GenAI反馈与传统方式，发现AI在提升问题深度和批判性评价方面具有特定优势。（摘要中提及：地点、规模、做法、效果）
11. **86** Integrating Generative AI Scaffolding into the Teaching–Learning Cycle: A Case Study of Argumentative Writing in an Indonesian Junior High School — 高价值案例：在资源受限的印尼初中，将GenAI脚手架嵌入“教学-学习循环(TLC)”各阶段。通过预设指令而非开放式Prompt控制AI输出，有效支持议论文写作，具备极强的流程嵌入借鉴意义。（摘要中提及：时间、地点、规模、做法、效果）
12. **85** Navigating the AI Revolution: Evaluating the Impact of Large Language Models on Legal Translation Teaching and Learning — 南京农业大学法律翻译硕士课程实证研究，对比LLM辅助与传统教学。发现LLM提升术语准确率和速度，但削弱批判性思维并引发伦理风险，提出脚手架式教学框架。（摘要中提及：地点、规模、做法、效果、局限）
13. **85** Associations of ChatGPT-assisted writing instruction with english writing performance, motivation, and anxiety among Chinese vocational college students: a nonequivalent control group study — 中国职业院校英语写作教学实证研究，对比ChatGPT辅助组与对照组。短期提升显著但长期效果存疑，且存在班级混淆变量局限，证据严谨。（摘要中提及：时间、地点、规模、做法、效果、局限）
14. **85** Artificial Intelligence-Simulated Chemical, Biological, Radiological, Nuclear, and Explosive Training for Prehospital Emergency Teams: A Single-Group Pre-Post Quasi-Experimental Innovation Report — 急救人员CBRNE培训中引入AI模拟。单组前后测显示危险感知和沟通效能显著提升，提供了职业培训场景下AI辅助教学的具体效果数据。（摘要中提及：时间、地点、规模、做法、效果、局限）
15. **85** A mixed-effects modeling analysis on the role of multimodal GenAI-based instruction on EFL learners’ reading comprehension, reading motivation, and reading anxiety — 西安培华学院等机构的实证研究，通过随机对照实验证实多模态GenAI教学显著提升EFL学生阅读理解、动机并降低焦虑，效果持久。（摘要中提及：时间、地点、规模、做法、效果）
16. **85** Index-Specific Gains in EFL Spoken Performance: Empirical Evidence From Short-Term AI Chatbot Intervention Among Chinese Learners — 上海交通大学39名本科生使用豆包AI进行口语干预，前后测显示流利度、准确度等指标显著提升及自我效能感增强。（摘要中提及：地点、规模、做法、效果）
17. **85** Effects of ChatGPT generated resistance training on physical fitness in 11–12-year-old children: A randomized controlled trial — 土耳其小学体育课RCT，对比ChatGPT生成与专家设计的抗阻训练。AI组优于对照组但弱于专家组，证明AI辅助有效但非等效，需专业指导。（摘要中提及：地点、规模、做法、效果、局限）
18. **85** فاعلية توظيف ChatGPT في إعداد أسئلة تعليمية متدرجة لتنمية المشاركة الصفية لدى طالبات الصف الثالث الابتدائي في مادة لغتي — 沙特小学三年级语文课准实验研究，教师用ChatGPT生成分级问题，实验组课堂参与度显著高于对照组（提升18.6分 vs 4.05分）。（摘要中提及：时间、地点、规模、做法、效果）
19. **85** Leveraging Network Analytics to Examine the Impact of Generative Artificial Intelligence-Assisted Feedback on Inquiry-Based Discussion — 研究GAI反馈对师范生探究式讨论的影响，发现高绩效组依赖AI生成想法但未提升高阶思维。为教师设计避免认知外包的任务提供警示。（摘要中提及：地点、规模、做法、效果）
20. **82** Exploring academic achievement and learning motivation in LLM-supported project-based learning: a quasi-experimental study — 安徽某高校软件工程大一学生进行为期4周的LLM辅助项目式学习（PBL）准实验。虽未披露具体提示词，但提供了详细的三维评分量规（过程、作品、答辩），证实了AI对学业成绩的提升效果，为教师设计基于量规的AI-PBL评价改造提供实证参考。（摘要中提及：时间、地点、规模、做法、效果）
21. **82** AI-supported virtual scenarios in tourism education: a quasi-experimental study of students’ adaptation to artificial ıntelligence and foreign language engagement — 土耳其Ondokuz Mayıs大学旅游管理专业准实验研究。AI虚拟场景显著提升学生对AI的适应性和英语学习参与度，减少口语焦虑，但样本较小且依赖自报数据。（摘要中提及：时间、地点、规模、做法、效果、局限）
22. **82** Changing attitudes toward AI but not problematic digital device use: a quasi-experimental evaluation of an online digital self-regulation programme with a generative AI component for preservice early childhood teachers — 准实验评估职前教师数字自律课程（含AI组件）。发现改变了AI态度但未减少问题性设备使用，严谨的实证设计揭示了预期与现实的差距。（摘要中提及：时间、地点、规模、做法、效果、局限）
23. **82** Effects of Guided Generative AI Use on Translation Quality and Translation Self-Efficacy Among Education Students Majoring in Filipino — 菲律宾教师教育专业学生的准实验研究，证实引导式使用GenAI能显著提高翻译质量，但对部分自我效能感维度无显著改善。（摘要中提及：地点、规模、做法、效果）
24. **82** A Five-Lesson Locally Deployed Generative Artificial Intelligence Module for Low-Resource High School Digital Media Education: A Single-Group Pilot Study in a Mixed-Enrollment School — 河北北方某高中50名学生在本地部署的低资源AI模块中学习数字媒体，前后测显示AI素养指数显著提升，提供了低成本实施路径证据。（摘要中提及：地点、规模、做法、效果）
25. **82** How EFL Students Evaluate and Adapt ChatGPT Suggestions in Argumentative Writing: A Case Study — 印尼私立大学EFL写作课案例，通过质性研究揭示学生如何利用ChatGPT进行论证构建、评估建议及自我调节，细节丰富且具落地性。（摘要中提及：时间、地点、规模、做法、效果、局限）
26. **82** The Effects of Artificial Intelligence-Based Dynamic Written Corrective Feedback on Second Language Writing and User Sentiment — 准实验对比AI与教师反馈对二语写作影响。发现教师反馈在流利度和功能 adequacy 上优于AI，但学生认为AI易用且有帮助。提示教师需警惕AI在深层语言运用上的局限。（摘要中提及：时间、规模、做法、效果、局限）
27. **82** Exploring the Impact of ChatGPT on College Students' Mathematical Creativity: A Quasi-Experimental Study — 大学生数学创造力ChatGPT准实验。发现AI提升创造力和自我效能，但损害元认知评估准确性。这一“负向/警示”结论对教师设计防依赖策略极具参考价值。（摘要中提及：做法、效果、局限）
28. **82** Generative AI in Teacher Education: Applying OER-Enabled Pedagogy — 亚洲女子大学硕士课程案例，结合GenAI与OER让学生创作关于AI教育的电子书。详细描述了从内容生成到开放出版的完整流程及保持学生主体性的策略，为教师设计综合性AI辅助项目式学习提供了高价值参考。（摘要中提及：地点、做法、效果）
29. **80** ChatGPT-Assisted versus Traditional Instruction: Short-Term Arabic Vocabulary Achievement in an Islamic Boarding School — 印尼伊斯兰寄宿学校阿拉伯语词汇教学实验，显示ChatGPT辅助组短期成绩显著优于传统组，但作者指出仅反映综合得分提升而非长期保留。（摘要中提及：时间、地点、规模、做法、效果、局限）
30. **80** Beyond role‐play: A data‐grounded cognitive LLM simulation to enhance teacher self‐efficacy in collaborative learning design — 日本在职数学教师试点使用LLM驱动的协作学习模拟系统，该工具通过数据接地认知模拟提升了教师的设计自我效能感。（摘要中提及：地点、规模、做法、效果）
31. **78** The Effect of ChatGPT-Assisted Project-Based Storytelling on EFL Students’ Speaking Skills and Collaborative Competence — 印尼初二EFL课堂对比ChatGPT辅助与非辅助的项目式讲故事教学。研究聚焦口语与协作能力，通过前后测量化显著差异，为语言教师在PBL中嵌入AI支架以提升特定软技能提供了可借鉴的效果证据。（摘要中提及：地点、规模、做法、效果）
32. **78** Generative AI as a Metacognitive Coach: Multi-Case Evidence of Transforming Learner Autonomy in Higher Education — 多案例研究GenAI作为元认知教练促进自主学习。描述了学生从“求答案”到“反思策略”的行为转变，为教师设计引导AI进行深度学习的提示词或任务框架提供思路。（摘要中提及：地点、做法、效果）
33. **78** Generative Artificial Intelligence (GenAI) Meets Assessment: Experimental Insights into Teacher Candidates' Attitudes and Acceptance — 准实验研究展示了职前教师利用不同模态（文本/视觉/视频）GenAI开发绩效任务的实践。核心发现是工具类型显著影响态度转变，提示教师在培训中应多元化引入AI工具以优化接受度，具有较好的设计参考价值。（摘要中提及：规模、做法、效果）
34. **75** Generative AI-supported instruction and higher-order thinking dispositions in teacher education: a mixed-methods quasi-experimental study — 土耳其Bolu Abant İzzet Baysal大学职前语文教师研究。Gemini辅助教学10周后，批判性与创造性思维倾向与控制组无显著差异，定性数据显示感知复杂。（摘要中提及：时间、地点、规模、做法、效果、局限）
35. **75** Effectiveness of AI Writing Tools on English Academic Writing: An Action Research — 不丹初中英语写作行动研究。有前后测数据证明AI工具提升成绩，且详细列出了样本小、无对照组等局限，是典型的真实落地案例。（摘要中提及：地点、规模、做法、效果、局限）
36. **75** Beyond the Rural AI Divide: An Ecological Account of Chinese EFL Teacher Agency in GenAI Integration — 对中国农村高中英语教师GenAI整合行为的质性案例研究，揭示教师在资源受限下呈现创造性、选择性或防御性等不同代理模式。（摘要中提及：地点、规模、做法、效果、局限）
37. **75** Strategic GenAI Use and Dependency Risk: Mapping Learner–AI Configurations in Higher Education — 墨西哥私立大学工程本科生研究，通过问卷和访谈映射学生使用GenAI的策略性与依赖性配置，揭示高策略使用常伴随依赖风险。（摘要中提及：地点、规模、做法、效果、局限）
38. **75** Reform of Teaching Mode for Environmental Design Courses Empowered by Generative AI: A Case Study of the 3D Spatial Design Course — 广东某高校环境设计课程实证研究，86名学生使用AIGC闭环教学模式，绘图效率提升56.9%，方案创新提升21.9%。（摘要中提及：地点、规模、做法、效果）
39. **75** Critical AI Literacy, Learner Agency, and Student Wellbeing: A Pre–Post Study of a Scaffolded AI Intervention Among South Asian Tourism Students in Transnational Higher Education in Denmark — 针对南亚留学生的批判性AI素养干预。通过三次工作坊（伦理、偏见评估、学术诚信）提升学生福祉和自我效能。提供了从“禁止”转向“结构化引导”的教学设计思路，侧重素养而非单科成绩。（摘要中提及：地点、规模、做法、效果）
40. **75** When ChatGPT Encounters Chemistry-Related Misinformation: Exploring Student Responses to AI-Generated Explanations — 印尼化学教育案例，学生用ChatGPT验证错误信息。发现多数错误信念难以通过简单问答修正，警示教师在利用AI培养批判性思维时需设计更深层的干预策略而非仅依赖工具输出。（摘要中提及：地点、规模、做法、效果、局限）

## 其他

- 第一级粗判淘汰：48 条（保留在 pool.jsonl，便于复查误杀）。
- 已写成正式案例卡：2 条（ATC-016、ATC-019），不再列入高分候选。
- 完整字段见 candidates/pool.jsonl；Notion「候选线索池」同步其中的高分候选。
