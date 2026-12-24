---
id: ATC-009
title: 清华大学 MAIC 多智能体课堂：AI 教师、AI 助教与 AI 学伴共同授课，500 多名学生三个多月的教学实践与行为分析
title_en: "From MOOC to MAIC: Reshaping Online Teaching and Learning through LLM-driven Agents (Yu et al., arXiv:2409.03512, 2024)"
stage: 高校
perspective: 教与学
ai_role: 课堂协作与探究脚手架
deployment_mode: 机构自建或定制系统
evidence_level: 系统化课程实证报告
subject: 人工智能（“迈向通用人工智能”）、学习科学（“大学如何学”）
country_region: 中国
location: 中国·北京·清华大学（教育研究院与计算机科学与技术系）·MAIC 平台
time_window: 论文发布于 2024-09-05；教学实践持续三个多月，具体学期出处未披露
participants: 500 多名学生志愿者；教师志愿者；清华大学教育研究院与计算机科学与技术系研究团队；平台开发人员
scale_coverage: 2 门课程、500 多名学生、超过 100,000 条学习行为记录；三个多月的教学实践
language: 英语（论文语言；课程授课语言出处未单独说明）
source_language: 英语
institution_or_role: 清华大学 MAIC（Massive AI-empowered Course）项目团队
tools_models:
  - MAIC 平台上的大语言模型驱动多智能体：AI 教师、AI 助教、AI 学伴（课堂小丑、深度思考者、笔记员、好奇者）、管理者智能体、分析智能体
  - GPT-4V（课件多模态预处理）
  - 多种基座模型（通过微调或提示调优）
  - 检索增强生成（RAG，用于整合拓展课程材料）
stage_of_activity:
  - 课程准备（课件结构化与教学脚本生成）
  - AI 主导的课堂讲授与提问
  - 课堂讨论与学伴互动
  - 模块测验与期末考试
  - 学习分析
reusability: 中
subject_area: 跨学科或通用
model_era: GPT-4 级模型（2023–2024）
evidence_detail:
  sample_n: 500
  sample_unit: 学生（约数）
  duration: 三个多月
  implementer: 研究团队
  outcome_types:
    - 客观学业成绩
    - 行为与使用数据
    - 自评与满意度
  tested_without_ai: 否
  independent_evaluation: 否
practicality:
  cost_access: 需机构平台或定制开发
  resource_level: 高
  class_size: "大班或大规模（>60 人）"
  teacher_prep: 中
unesco_cft:
  - 4.3 AI-enhanced pedagogical transformation
  - 1.1 Human agency
followup:
  status: 未回访
  last_checked: null
  note: ""
verified_date: 2026-12-23
source_urls:
  - https://arxiv.org/abs/2409.03512
  - https://learning.tsinghua.edu.cn/
  - https://learning.tsinghua.edu.cn/xxyfzxm/aitown/maic.htm
tags:
  - 多智能体课堂
  - AI教师
  - AI学伴
  - 中国高校
  - 在线课程
  - 学习分析
status: 已更新
notion_page_id: "43e58c9276f78192b563f1069cdfac5c"
---

# 清华大学 MAIC 多智能体课堂：AI 教师、AI 助教与 AI 学伴共同授课，500 多名学生三个多月的教学实践与行为分析

## 教师速读卡

- **做了什么**：清华大学在 MAIC 平台上开了两门由 AI 教师、AI 助教和四类性格各异的 AI 学伴共同授课的课程；教师只需上传课件并校对系统生成的教学脚本，500 多名学生志愿者参加了三个多月。
- **效果如何**：学生认为 AI 教师讲清了课程目标（4.12/5），但对“帮我了解自己的优势和不足”评分最低（3.51/5）；课内聊天越积极，测验成绩越高。没有对照组，高阶思维结果是自陈感知。
- **我可以怎么试**：【推论】先只用一个 AI 学伴：给它设定“好奇的同学”人设，在你的录播课或自学材料旁边追问学生，比一下就上整套 AI 授课风险小得多。
- **需要准备**：完整的课件、校对 AI 生成讲稿的时间；整套多智能体课堂需要专门平台。
- **最大的坑**：学生更喜欢“连续模式”被动听课，主动参与反而减少；有学生觉得 AI 授课机械、课后无法追问不同的解释。

## Teacher Quick Card

- **What they did**: Tsinghua University ran two courses on its MAIC platform taught by an AI teacher, an AI teaching assistant and four AI classmates with distinct personalities. Teachers uploaded slides and proofread the generated teaching scripts. More than 500 student volunteers took part over three-plus months.
- **What happened**: Students rated the AI teacher highly for communicating course goals (4.12/5) but lowest for helping them understand their own strengths and weaknesses (3.51/5). More in-class chat was associated with higher quiz scores. There was no control group, and the higher-order-thinking results are self-reported.
- **Try it yourself** [Inference]: Start with a single AI classmate, for example a "curious peer" persona that asks students questions alongside your recorded lecture or reading. That is far lower risk than a full AI-taught course.
- **What you need**: Complete slides and time to proofread AI-generated scripts. A full multi-agent classroom requires a dedicated platform.
- **Biggest pitfall**: Students preferred the passive "continuous" mode, which reduced active participation, and some found the AI lectures mechanical, with no way to ask the teacher for a different explanation afterwards.

## 基本档案（时间、地点、人员与覆盖面）

- **时间**：论文 2024 年 9 月 5 日发布于 arXiv；研究描述为持续三个多月的教学实践，具体学期出处未披露。
- **地点**：中国北京，清华大学；在线平台为 MAIC。
- **人员**：500 多名学生志愿者和教师志愿者；清华大学教育研究院、计算机科学与技术系研究团队。研究经清华大学科学技术伦理委员会批准（THU-04-2024-56）。
- **覆盖面**：两门课程——人工智能课程“迈向通用人工智能”（TAGI）和学习科学课程“大学如何学”（HSU）；超过 100,000 条学习行为记录。
- **背景**：清华新闻网 2024 年 3 月 5 日报道，清华大学于 2023 年 9 月 28 日启动人工智能赋能教学试点课程工作，2023 年秋季学期开始八门课程试点，2024 年计划开展 100 门人工智能赋能教学试点课程。

## 教学背景与核心痛点

- MOOC 用一套预先录制的视频服务成千上万背景不同的学习者，教学节奏由教师预先决定，个性化空间很小。
- 在线学习长期存在完成率低、学习效果不佳的问题，缺乏持续指导和个性化支持是重要原因。
- MAIC 的目标是利用大语言模型驱动的多智能体系统构建 AI 增强课堂，在规模化与个性化之间取得平衡。

## 教学与技术设计（如何设计）

- **教师侧课程准备**：教师只需上传教学课件；系统对课件进行多模态预处理（当前实现基于 GPT-4V）、生成页面描述并抽取知识结构；在规划阶段，教师（及授权助教）**校对和完善**生成结果；系统据此生成讲授、提问等教学动作和教学脚本。教师上传的拓展课程材料会被切分，并通过检索增强生成（RAG）整合进不同智能体。
- **学生侧“1 名学生 + N 个 AI 智能体”**：
  - **AI 教师**：控制学习进度、讲解课程内容、提出问题、切换幻灯片；
  - **AI 助教**：维持课堂秩序，防止内容偏离；
  - **AI 学伴**：预设四类具有不同性格的学伴——课堂小丑、深度思考者、笔记员、好奇者，用户也可以自定义学伴；
  - **管理者智能体**：通过会话控制器根据课堂状态决定下一个发言的智能体或教学动作；
  - **分析智能体**：分析学习表现。
- **课堂模式**：互动模式下 AI 教师讲完一句后需要学生回应才继续；连续模式下选定的智能体从头到尾授课，学生不需要输入。
- **人机边界**：MAIC 采用“人在回路”设计原则，教师可以在必要时介入并引导 AI 的决策；作者也指出 AI 学伴无法完全复制人与人交流的细微之处，因此鼓励学生同时与 AI 和人类同伴互动的混合模式。

## 实际使用方式（如何用 AI）

- 学生选择 AI 教师和其他智能体角色（如助教、思考者、笔记员）进入课堂。
- 学生可以随时打断教师、提问和参与讨论，智能体根据学生表现持续调整教学过程与部分内容。
- 学生的课堂行为中，**60.9%** 是主动寻求知识、信息或提问，例如“能用简单的话解释一下 transformer 结构吗？”；**11%** 是管理类行为，例如“请回到上一页幻灯片”“请用更简单的方式解释”。
- 学生倾向于选择连续模式，认为这样思路不会被打断；有学生在没听懂时暂停，查看幻灯片和文本框。

## 实证效果与关键数据（达到了什么效果）

- **课程质量问卷**：学生完成课程后填写问卷。“AI 教师清楚地传达了重要的课程目标”均分 **4.12/5**（SD 0.66）；“AI 教师鼓励课程参与者探索新概念”均分 4.03（SD 0.73）；“AI 教师提供的反馈帮助我了解自己的优势和不足”相对较低，均分 **3.51**（SD 0.94），作者认为 AI 教师在教学中可能缺乏个性化和适应性，原因可能是所有学生使用相同的脚本。
- **测验成绩**：模块测验平均出勤率 76.3%，期末考试出勤率 73.3%；测验成绩（标准化为百分制）从 **53.3%**（模块 2）到 **82.4%**（模块 4）不等。
- **互动与成绩**：课内聊天消息的数量和长度与测验成绩正相关；控制模块 1 成绩后，课内聊天参与度能显著预测更高的测验成绩。
- **技术接受度**：课程前后对比，学生对生成式 AI 工具的接受度显著提高（N = 111，t = 3.05，p = 0.002）。
- **高阶思维（自陈）**：学生自陈课程对抽象思维（t = 2.32，p = 0.02）和批判性思维（t = 2.37，p = 0.02）的积极影响显著上升。
- **访谈**：有学生表示 AI 会针对自己的问题继续追问，感觉被引导着更深入地思考；也有学生认为即时问答和即时反馈很有价值。

## 意义、价值与可迁移性（意义和价值）

- **价值**：提供了由 AI 教师、助教和学伴组成的多智能体课堂形态，探索 AI 主导授课模式；教师的工作转向准备课件、校对脚本和设计智能体。
- **平台扩展**：清华大学学生学习与发展指导中心介绍，MAIC 入选教育部国家智慧教育平台首批 AI 示范应用，已服务全国超过 30 万用户、产生超过 2000 万次用户交互。
- **可复制前提**：教师提供并校对课程材料；需要平台支持课件结构化、教学脚本生成和多智能体调度。
- **适用边界**：目前证据来自两门课程的志愿者学生，属于初步观察，没有对照组。
- **给教师的教学设计要点**：
  1. **流程嵌入点**：【出处】教师的工作集中在课前：上传课件，校对和完善系统抽取的页面描述、知识结构与教学脚本，并可上传拓展材料（经 RAG 整合进各智能体）；课中采用“人在回路”，教师必要时介入。
  2. **提示词/护栏设计**：【出处】AI 助教负责维持课堂秩序、防止内容偏离；管理者智能体决定下一个发言者；互动模式下 AI 教师讲完一句要等学生回应才继续。【推论】若只用通用工具，可以把“每讲一段必须等学生回答”写进提示词，模拟互动模式。
  3. **作业与评价怎么改**：【出处】课内聊天消息的数量和长度与测验成绩正相关，控制前序成绩后仍显著；关于个性化反馈的评分最低，作者归因于所有学生使用相同脚本。【推论】把课内提问与回应计入过程性评价，鼓励学生主动和 AI 对话而不是只听。
  4. **避坑提醒**：【出处】学生偏好被动的连续模式，作者指出这可能限制主动参与和批判性思维；系统可能减少教师的直接参与、影响师生关系；AI 学伴不能完全替代真实同伴，作者鼓励人机混合互动。研究没有对照组。

## 踩坑、局限与反思

- **被动学习**：学生偏好连续模式，作者指出这种被动方式可能限制主动参与和批判性思维，未来应主动鼓励学生互动。
- **缺乏深度讨论**：有学生表示课后无法再向教师追问不同的解释；也有学生认为教师授课“相当机械”，课程理论丰富，但几乎没有生活层面的思考和启发。
- **个性化不足**：关于了解学生优势和不足的反馈评分相对较低。
- **师生关系与同伴互动**：作者指出系统可能减少人类教师的直接参与，影响师生关系；AI 学伴不能完全替代真实同伴互动。
- **公平问题**：作者提示个性化可能带来公平和平等方面的风险。
- **测量局限**：高阶思维的结果基于学生对影响的感知，并非对能力本身的测量；研究为初步分析，没有对照组。

## 原始出处与核查记录

- [arXiv: From MOOC to MAIC: Reshaping Online Teaching and Learning through LLM-driven Agents](https://arxiv.org/abs/2409.03512)
- [清华大学学生学习与发展指导中心：MAIC 介绍与课程](https://learning.tsinghua.edu.cn/)
- [清华大学学生学习与发展指导中心：AI小镇 · MAIC（平台规模数据出处）](https://learning.tsinghua.edu.cn/xxyfzxm/aitown/maic.htm)
- 核查记录：2026-12-22 下载 arXiv 论文全文，核对课程、样本、平台设计、问卷与测验数据及局限；并核对清华 MAIC 介绍页与新闻稿中的背景信息；链接可访问。背景信息另参考清华新闻网 2024-03-05 报道《人工智能赋能教育教学：推动人才培养体系重塑，引领高等教育教学变革新篇章》，该报道原链接在 2026-12-22 复核时已返回 404，故未列入出处链接。
- **关键数字定位**（页码为 arXiv 论文 PDF 页序）：
  - 课程问卷 4.12（SD 0.66）、4.03（SD 0.73）、3.51（SD 0.94）：PDF 第 10 页。
  - 测验出勤 76.3%、期末出勤 73.3%、测验成绩 53.3%–82.4%：PDF 第 11 页。
  - 技术接受度 N = 111、t = 3.05、p = 0.002，抽象思维 t = 2.32、批判性思维 t = 2.37：PDF 第 12 页。
  - 学生偏好连续模式：PDF 第 10–11 页。
  - 国家智慧教育平台示范应用、超过 30 万用户、2000 万次交互：已人工核对（2026-12-23），准确。出处为[清华大学学生学习与发展指导中心「AI小镇 · MAIC」页](https://learning.tsinghua.edu.cn/xxyfzxm/aitown/maic.htm)：“平台入选教育部国家智慧教育平台首批AI示范应用，已服务全国超过 30 万用户、产生超过 2000 万次用户交互。”[清华大学新闻网 2026-09-29 转载人民网报道《清华大学：数智赋能 育人有“AI”》](https://www.tsinghua.edu.cn/info/1182/128493.htm)写法一致，并注明“截至2026年9月”。
- 核查记录（v3 回填）：2026-12-23 重新获取原始出处，逐项定位关键数字，并为教学设计要点标注【出处】/【推论】。
- 人工核对记录：2026-12-23 在指导中心「AI小镇 · MAIC」页找到平台规模数据原文，原先标“待人工核对”的条目已确认，数字不变；出处链接补入该页。
