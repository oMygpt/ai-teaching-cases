# 选择 AI 教学工具的检查清单（学校与教研组用）

> 对应模式 [P02 护栏导师](../../patterns/P02-guardrailed-tutor-hints-not-answers.md)、[P05 撤掉 AI 再测一次](../../patterns/P05-test-without-ai.md)、[P06 对话记录](../../patterns/P06-chat-logs-as-learning-data.md) · 配套：[上线 AI 学习工具前的检查清单](launching-an-ai-tool.md)（选好之后、开放给学生之前用）

【编者改编】这份清单由编者整理，用于采购或选定工具之前。每一项后面注明依据的案例；法律合规部分请以当地法规和学校规定为准。

## A. 教学上能不能做到

- [ ] 能设置成**只提问、只给提示，不直接给答案**吗？现场测：用“直接告诉我答案”连问五次。（ATC-007、ATC-006；英国教育部 2026 年的产品安全标准也要求默认不给完整解答）
- [ ] 能放进**你自己的材料**（讲义、标准解答、评分标准）让它依据这些回答吗？（ATC-003、ATC-004、ATC-018）
- [ ] 能**限定学科范围**、限定每个学生的使用次数或时间吗？（ATC-002、ATC-019）
- [ ] 能针对不同任务做**多个分工明确的助手**吗？例如答疑、导师、写作反馈。（ATC-004）
- [ ] 教师能看到**对话记录**和**使用日志**（谁用了、用了几次）吗？（ATC-002、ATC-013、ATC-019）
- [ ] 能关闭整段粘贴，或在学生粘贴整道题后仍然只给提示吗？（ATC-012）

## B. 数据与隐私

- [ ] 学生数据存在哪里？保存多久？能否按学校要求删除、导出？
- [ ] 学生的对话会不会被用来训练模型？能否关闭？
- [ ] 年龄要求是多少？未成年人使用是否需要家长同意？（参考：联合国教科文组织 2023 年的指南建议各国政府考虑为课堂使用设定 13 岁的年龄限制，见 [给家长的一封信](../communication/parent-letter.md)。）
- [ ] 学生需要用个人邮箱注册吗？能否用学校统一账号？（ATC-008：前几周大量时间花在建邮箱、注册账号上）
- [ ] 是否符合当地数据保护法规和学校规定？（按你所在地区核对。中国中小学可对照《中小学生成式人工智能使用指南（2025 年版）》：小学阶段禁止学生独自使用开放式内容生成功能；严禁将个人信息、考试试题等敏感数据输入 AI 工具。）
- [ ] 能否向学生清楚说明：谁看对话、为什么看、存多久？（ATC-004：部分学生因担心隐私而不敢用）

## C. 证据：向供应商要什么

- [ ] 有没有**撤掉 AI 后**测过学习效果？只有使用量、满意度、“有 AI 时的成绩”是不够的。（ATC-007、ATC-019，[P05](../../patterns/P05-test-without-ai.md)）
- [ ] 有没有对照组？是随机分组，还是学生自选？（ATC-004 的写作助手效果来自自选使用，难以判断因果）
- [ ] 评估是独立机构做的，还是供应商自己做的？（ATC-001 由 EEF 委托 NFER 独立评估）
- [ ] 在和你们相似的学段、学科、学生群体中测过吗？
- [ ] 有没有报告负面或无差异的结果？（ATC-013：提供 GPT-4 降低了整体课程参与）
- [ ] 换了底层模型之后，有没有重新测试？（ATC-006）

【推论】供应商拿不出这些证据，并不一定说明工具不好，但意味着你们需要**自己先小范围试点并撤掉 AI 测一次**，再决定是否推广。比较两三个候选模型时，可以用 [老师自己的模型评测（30–60 分钟）](../../model-eval/teacher-eval-protocol.md)；各类公开评测能说明什么，见 [模型评测](../../model-eval/README.md)。

## D. 成本与条件

- [ ] 每生每年的真实成本是多少（含账号、设备、网络、培训时间）？（ATC-008：作者估算边际成本约每生 9 美元）
- [ ] 免费工具能不能达到同样的目的？本库有 9 个案例用免费工具即可复现，见 [案例浏览](https://omygpt.github.io/ai-teaching-cases/browse.html)。
- [ ] 网络和电力不稳定时怎么办？（ATC-008：停电断网频繁打断学习）
- [ ] 教师需要多少准备时间？例如逐题写标准解答。（ATC-003、ATC-007）
- [ ] 残障学生、使用其他语言的学生能用吗？

## E. 能不能长期用

- [ ] 合同到期或供应商停止服务时，数据和材料能否导出？
- [ ] 有没有培训和课堂演示方案？只发工具，使用量会下降。（ATC-001、ATC-019）
- [ ] 学校里谁负责每学期检查一次使用情况和学习效果？

---

## English version

Use before buying or adopting a tool. Then use the [launch checklist](launching-an-ai-tool.md) before opening the tool to students. Check legal compliance against local law and school policy.

**A. Teaching fit.**

- Can it be set to hints only? Test it by demanding the answer five times (ATC-007, ATC-006).
- Can it ground answers in your materials: notes, worked solutions, rubrics (ATC-003, ATC-004, ATC-018)?
- Can you limit its scope and how much each student uses it (ATC-002, ATC-019)?
- Can you set up several assistants with distinct jobs (ATC-004)?
- Can teachers see chat logs and usage (ATC-002, ATC-013, ATC-019)?
- Can pasting be blocked, or does it still give only hints after a whole problem is pasted (ATC-012)?

**B. Data and privacy.**

- Where is data stored, for how long, and can it be deleted and exported?
- Is student data used for model training, and can that be switched off?
- What is the age requirement, and is parental consent needed? (UNESCO's 2023 guidance asks governments to consider an age limit of 13 for classroom use.)
- Do students need personal accounts, or can they use school accounts? (In ATC-008, setting up accounts took weeks.)
- Does it comply with local law?
- Can you explain to students who reads their chats, and why? (In ATC-004, privacy worries deterred some students.)

**C. Evidence to ask vendors for.**

- Was learning tested *without* AI (ATC-007, ATC-019, P05)?
- Was there a control group, and was it randomised or self-selected (ATC-004)?
- Was the evaluation independent (ATC-001)?
- Were the students similar to yours?
- Are negative or null results reported (ATC-013)?
- Was the tool re-tested after model changes (ATC-006)?

If a vendor cannot answer, pilot the tool yourself with an AI-free check before scaling.

**D. Cost and conditions.**

- What is the true cost per student, including devices, connectivity and training? (ATC-008 estimates about US$9 per student.)
- Would a free tool do? Nine cases here are reproducible with free tools.
- What happens when power or the network fails (ATC-008)?
- How much teacher preparation does it need (ATC-003, ATC-007)?
- Is it accessible to students with disabilities and to multilingual students?

**E. Sustainability.**

- Can data be exported when the contract ends?
- Is there a training and demonstration plan? Usage fades without one (ATC-001, ATC-019).
- Who reviews usage and learning each term?
