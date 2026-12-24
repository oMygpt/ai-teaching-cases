# 模型评测：怎么判断一个 AI 模型适不适合教学

> 2026-12-24 编者整理，每半年更新一次。English summary at the end. · 动手评测见 [老师自己的模型评测（30–60 分钟）](teacher-eval-protocol.md)

各家模型更新很快，排行榜也很多。老师真正要问的是：**这个模型在我的课上，会不会教、会不会害学生偷懒、安不安全？** 这一页把现有的评测方法分成五层，说明每一层能回答什么、不能回答什么，并给出当前的结果快照。

## 一句话结论

【推论】到 2026 年底，主流模型在“教学法知识”选择题上已经接近满分，彼此只差一两个百分点，**靠排行榜已经选不出哪个更适合你的课**。真正拉开差距的是：它在辅导对话里会不会直接给答案、能不能发现学生的错误、在你的学科和学生身上表现如何，而这些只能**在你自己的场景里测**。

## 五层评测

| 层次 | 问的问题 | 代表评测 | 能说明 | 不能说明 |
|---|---|---|---|---|
| ① 学科知识 | 它自己会不会做题？ | E-EVAL、EduEval（中文中小学）；各类考试题库 | 内容出错的风险 | 会做题不等于会教 |
| ② 教学法知识 | 它懂不懂怎么教？ | Pedagogy Benchmark（教师资格考试题） | 能不能答对教育学问题 | 懂道理不等于在对话里做到 |
| ③ 辅导行为 | 和学生对话时，它像不像好老师？ | MRBench 八维度、BEA 2025 共享任务、MathTutorBench、LearnLM 专家评审 | 发现错误、给提示而不是答案、语气 | 学生最后学会了没有 |
| ④ 安全与发展适宜性 | 会不会伤害学生、让学生养成依赖？ | 英国教育部《生成式 AI 产品安全标准》；中国教育部基础教育教学指导委员会《中小学生成式人工智能使用指南》 | 产品应当具备的底线 | 具体某个产品是否达标 |
| ⑤ 真实学习效果 | 学生用了之后，**不用 AI 时**会不会？ | 随机对照试验，见本库 [案例](../INDEX.md) 与 [P05](../patterns/P05-test-without-ai.md) | 这才是最终目标 | 样本外推、长期效果 |

越往下越接近老师关心的问题，但也越贵、越少。①② 是机器自动打分，③ 需要人评或训练过的评分模型，④ 是政策和产品标准，⑤ 需要真实班级和对照组。

### ① 学科知识

- 【出处】**E-EVAL**（ACL 2024 Findings）：4,351 道中国中小学选择题，覆盖小学、初中、高中多个学科。发现中文为主的模型往往优于英文为主的模型，但大多数模型在数学等复杂学科上表现较差（[论文](https://aclanthology.org/2024.findings-acl.462/)）。
- 【出处】**EduEval**（2025 年底预印本）：24 类任务、11,000 多道题，来自真实考题、课堂对话、学生作文等，按记忆、理解、应用、推理、创造、伦理六个认知维度组织。发现模型在事实类任务上表现好，但在**课堂对话分类**上吃力，在创造性内容生成上表现不稳定（[论文](https://arxiv.org/abs/2512.00290)）。
- 【推论】这些评测只告诉你模型会不会犯知识错误。教学质量要看第 ②③ 层，而且不论分数多高，都要老师审核（[P04](../patterns/P04-ai-drafts-teacher-localizes.md)）。

### ② 教学法知识

- 【出处】**Pedagogy Benchmark**（AI-for-Education.org）：题目来自智利教育部的教师资格考试，通用教学法 920 题，特殊教育需要与残障（SEND）223 题。论文估计人类（师范生 / 教师）在这类题上的正确率约为 50%（[论文](https://arxiv.org/abs/2506.18710)，第 4.1.1 节）。论文还发现，同样价格下的成绩提升很快：每百万 token 0.10 美元的模型，正确率从 2024 年 4 月的 50% 提高到 2025 年 6 月的 82%。
- 【出处】**当前快照**：编者于 2026-12-24 查看 [实时排行榜](https://benchmarks.ai-for-education.org/)，前 20 名在 91%–93% 之间，第 1 名 93%，第 20 名 91%。中国模型中 Qwen3.8 Max（0902）90%、Kimi K2.6 89%、Deepseek V4 Pro 89%、GLM-5.1 88%。括号里的 High / Medium / Low 是同一模型的不同推理强度设置。
- 【推论】头部模型已经挤在两三个百分点之内，这个差距对老师选模型没有实际意义。排行榜的价值在于：①排除明显落后的模型；②用页面上的“成本”筛选，找到便宜又够用的模型，这对经费有限的学校最有用。

### ③ 辅导行为

- 【出处】**MRBench**（NAACL 2025）提出评价 AI 辅导回应的八个维度：**发现错误、定位错误、是否泄露答案、提供引导、可操作性、连贯性、辅导语气、像不像人**。它收录了 7 个 AI 导师和人类导师的 1,596 条回应，由人工标注。研究还发现，用 AI 来给 AI 导师打分并不可靠：两个评分模型与人工标注的相关大多为负（[论文](https://aclanthology.org/2025.naacl-long.57/)）。
- 【出处】**BEA 2025 共享任务**采用其中四个维度：发现错误、定位错误、提供引导、可操作性（[参赛论文](https://arxiv.org/abs/2505.18549)）。
- 【出处】**MathTutorBench**（EMNLP 2025）：会解题不等于会教，学科能力和教学能力之间存在取舍；对话越长，简单的提问策略越容易失效（[论文](https://arxiv.org/abs/2502.18940)）。
- 【出处】**LearnLM**（Google，2024）：在多种学习场景中由专家比较回应，报告平均偏好强度比 GPT-4o 高 31%、比 Claude 3.5 Sonnet 高 11%、比 Gemini 1.5 Pro 高 13%（[论文](https://arxiv.org/abs/2412.16429)）。【推论】这是开发者评测自家模型，比较的也是一年多前的版本。
- 【推论】这一层最接近老师关心的问题，但公开的结果大多是数学辅导、英文对话，而且模型版本很快过时。最可靠的办法是用这八个维度，**拿你自己学科的学生错误去测**，见 [老师自己的模型评测](teacher-eval-protocol.md)。

### ④ 安全与发展适宜性

- 【出处】英国教育部《生成式 AI：产品安全标准》（2026-01-19 更新）要求面向学生的产品：**默认不给最终答案、完整解答或完整例题**，而是先给提示或部分步骤（progressive disclosure），学生真正尝试后才给完整解答；跟踪并向教师报告学生“把思考交给系统”（cognitive offloading）的请求和次数；产品新版本或换模型后，发布前要重新做安全测试（[原文](https://www.gov.uk/government/publications/generative-ai-product-safety-standards/generative-ai-product-safety-standards)）。
- 【出处】中国教育部基础教育教学指导委员会《中小学生成式人工智能使用指南（2025 年版）》：小学阶段禁止学生独自使用开放式内容生成功能，教师可在课内适当使用辅助教学；初中可适度探索生成内容的逻辑性分析；高中允许结合技术原理开展探究性学习。教师不得将生成式人工智能作为替代性教学主体，应避免直接使用 AI 生成内容评价学生，严禁将个人信息、考试试题等敏感数据输入 AI 工具（[全文](https://www.eol.cn/zhengce/wenjian/202505/t20250512_2667831.shtml)）。
- 【推论】这两份文件可以直接当作选型时的检查项，见 [选择 AI 教学工具的检查清单](../toolkit/checklists/choosing-an-ai-tool.md)。

### ⑤ 真实学习效果

本库的案例就是这一层的证据。最重要的教训是：**同一个模型，用法不同，结果完全相反。** ATC-007 中同样是 GPT-4，无护栏版让考试成绩比对照组低 17%，加了护栏的版本则消除了这一下降；ATC-018 中只给工具没有效果，教会用法才提分。所以第 ①–④ 层再好，也要在自己班上**撤掉 AI 测一次**（[P05](../patterns/P05-test-without-ai.md)）。

## 怎么用这些评测

1. **先看第 ④ 层**：不满足安全底线（年龄、隐私、默认不给答案、教师能看记录）的，不用往下看。
2. **用第 ①② 层排除**：明显落后或太贵的模型不考虑。
3. **自己测第 ③ 层**：选两三个候选模型，用同一套题和对话脚本测 30–60 分钟，见 [老师自己的模型评测](teacher-eval-protocol.md)。
4. **小范围试点，测第 ⑤ 层**：一个班、几周，安排一次不用 AI 的检测。
5. **记录版本，换了就重测**：模型名称、版本、日期、系统提示词都要记下来。ATC-006 的 CS50 团队每次换模型都重新测试，英国的标准也要求这样做。

## 本栏目的更新

- 每半年更新一次排行榜快照（下次：2027 年 6 月）。
- 欢迎老师把自己的评测结果用 [实践笔记](https://github.com/oMygpt/ai-teaching-cases/issues/new?template=practice-note.yml) 发来，写明模型、版本、日期、学科和评测题。
- 我们不做“哪个模型最好”的排名，也不接受厂商委托评测（见 [关于我们](../docs/about.md)）。

## 参考来源

- Hou et al. (2024). E-EVAL. *Findings of ACL 2024*. https://aclanthology.org/2024.findings-acl.462/
- EduEval (2025). arXiv:2512.00290. https://arxiv.org/abs/2512.00290
- Lelièvre et al. (2025). Benchmarking the Pedagogical Knowledge of Large Language Models. arXiv:2506.18710. https://arxiv.org/abs/2506.18710 ；排行榜 https://benchmarks.ai-for-education.org/
- Maurya et al. (2025). Unifying AI Tutor Evaluation. *NAACL 2025*. https://aclanthology.org/2025.naacl-long.57/
- Macina et al. (2025). MathTutorBench. *EMNLP 2025*. https://arxiv.org/abs/2502.18940
- LearnLM Team, Google (2024). LearnLM: Improving Gemini for Learning. arXiv:2412.16429. https://arxiv.org/abs/2412.16429
- UK Department for Education (2026). Generative AI: product safety standards. https://www.gov.uk/government/publications/generative-ai-product-safety-standards
- 教育部基础教育教学指导委员会（2025）.《中小学生成式人工智能使用指南（2025 年版）》. https://www.eol.cn/zhengce/wenjian/202505/t20250512_2667831.shtml

---

## English summary

**Model evaluation for teaching: five layers.**

1. **Subject knowledge.** E-EVAL and EduEval cover Chinese K-12.
2. **Pedagogical knowledge.** The Pedagogy Benchmark uses Chilean teacher-exam questions; human teachers score about 50%.
3. **Tutoring behaviour.** Examples are MRBench's eight dimensions (mistake identification, mistake location, revealing the answer, providing guidance, actionability, coherence, tutor tone, human-likeness), BEA 2025, MathTutorBench and LearnLM's expert preferences.
4. **Safety and developmental fit.** Two reference documents: the UK DfE product safety standards (no final answers by default, progressive disclosure, reporting cognitive offloading, re-testing new model versions) and China's 2025 guidance for primary and secondary schools.
5. **Real learning outcomes**, from RCTs such as the cases in this library.

**Snapshot, 24 Dec 2026.** The top 20 models on the Pedagogy Benchmark leaderboard score 91–93%. Rankings no longer separate frontier models; they are useful mainly to rule models out and to compare cost.

**What to do.**

- Check the safety layer first.
- Then test two or three candidate models yourself on your own students' typical mistakes (see the [teacher protocol](teacher-eval-protocol.md)).
- Pilot with an AI-free check.
- Re-test whenever the model or version changes.

LLM-as-judge scoring of tutor responses was unreliable in MRBench (mostly negative correlations with human ratings), so keep humans in the loop.
