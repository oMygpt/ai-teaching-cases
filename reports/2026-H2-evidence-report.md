---
title: 2026 年下半年证据报告
period: 2026-H2
date: 2026-12-23
cases: 19
patterns: 6
---

# 2026 年下半年证据报告

> 每半年一份：案例库里的证据现在是什么样子、这半年发现了哪些问题、下半年补什么。English summary at the end.

## 一、证据概况（19 个案例）

| 维度 | 分布 |
|---|---|
| 研究设计 | 随机对照试验 9、准实验 3、课程实证报告 3、定性 3、大规模运行数据 1 |
| 证据强度（0–5） | 5 分 6 个，4 分 2 个，3 分 4 个，2 分 3 个，1 分 2 个，0 分 2 个 |
| 撤掉 AI 后测过学习效果 | 是 7、否 7、不适用 4、未披露 1 |
| 结果测量 | 自评与满意度 10、客观学业成绩 9、行为与使用数据 7、定性 5、作品质量评分 4、表现性评估 2、教师工作量 1（可多选） |
| 独立评估 | 3 个（ATC-001、005、012） |
| 实施者 | 研究者兼任课教师 9、研究团队 4、任课教师 3、学习者自主 2、研究团队设计并由教师实施 1 |
| 模型时代 | GPT-4 级 9、未披露 7、早期聊天模型 2、2025 年后的模型 1 |
| 成本 | 免费工具可复现 9、需机构平台或定制开发 6、需付费产品 3、未披露 1 |
| 学段 | 高校 11、K12 5、终身学习 3 |
| 地区 | 14 个国家，外加 1 个跨国开放课程（146 个国家） |

【推论】总体看，证据**偏强但偏窄**：一半以上是对照研究，8 个案例证据强度 ≥ 4；但研究集中在高校、由研究者主导，几乎都只测短期结果，近四成没有披露或没有用较新的模型。

## 二、六个模式的证据强度

| 模式 | 强度 | 最强证据 | 主要缺口 |
|---|---|---|---|
| [P01 教会用法](../patterns/P01-teach-usage-not-just-access.md) | 中等 | ATC-018 两项 RCT | 只有一门课直接比较了“给工具”和“教用法” |
| [P02 护栏导师](../patterns/P02-guardrailed-tutor-hints-not-answers.md) | 较强 | ATC-007、003 | 护栏只能止损还是能增益，取决于什么（[Q1](../patterns/open-questions.md)） |
| [P03 模拟 + 反馈](../patterns/P03-simulation-plus-structured-feedback.md) | 初步 | ATC-011、010 | 只有医学、小样本 |
| [P04 AI 初稿 + 教师把关](../patterns/P04-ai-drafts-teacher-localizes.md) | 中等 | ATC-001 | 没有测量学生学习 |
| [P05 撤掉 AI 再测](../patterns/P05-test-without-ai.md) | 较强 | ATC-007、012、003、008 | 长期效果 |
| [P06 对话记录当学情数据](../patterns/P06-chat-logs-as-learning-data.md) | 初步 | 描述性证据 | 没有研究检验“看记录调教学”是否提高学习 |

## 三、这半年的核查发现

v3 升级时，编者对照原文逐条重新核查了 19 张卡片。发现并改正的问题：

**事实错误**

- **ATC-018**：指导邮件发送时间原写“考前 1–2 周”，原文是**考前 1–2 天**（论文附录 D，PDF 第 30 页）。已改正，并删去原文没有的“花半小时”。

**表述夸大**

- **ATC-014**：标题原写“实测”，但研究只有学生自评问卷，没有知识测验。改为“自评显示”；“减轻教师负担”原文没有测量，已删去。
- **ATC-016、017、018、019**：摘要中有“证明”“规律”“黄金分工线”等原文没有的概括，已改为原文的说法或标为【推论】。

**派生数字**

- **ATC-008**：759 = 422 + 337 是编者相加的结果，原文没有直接写出，已在“关键数字定位”中标明。
- **ATC-017**：卡片写有“限时”，原文中找不到，已删去。

**结构缺失**

- 13 张卡片（ATC-001 至 013）缺少必填的“给教师的教学设计要点”，因为旧版校验脚本没有检查这一项。已补齐，校验脚本也已补上这项检查。

**仍待人工核对**（无法在可获取的原文中重新确认，已在卡片中标注）

- **ATC-001**：卡片写 108 所学校、464 名教师；搜索引擎摘要显示 EEF 项目页写有“86 所学校、为期三个月”。EEF 网站拒绝脚本访问，需要人工打开核对。
- **ATC-009**：“超过 30 万用户、2000 万次交互”未能定位到具体页面。
- **ATC-014**：Kendall 协调系数、相关系数和问卷人数，IEEE Xplore 拒绝脚本访问，需要人工核对。

【推论】教训：**校验脚本没检查的东西，就会缺**。v3 校验把“标记、页码、教学设计要点”都变成了硬性检查。

## 四、筛选流程的发现

- 给线索池 70 条线索回填期刊信息后：已收录期刊 37、待人工核查 16、预印本 7、未知 10。
- **启发分最高的几条线索（88、85、82、82 分）都在“待人工核查”的期刊上**：这些期刊不在 DOAJ、核心名单或任何国家期刊名单中。如果没有期刊检查，它们会最先被深核。现在 POOL.md 会标 ⚠。

## 五、下半年优先方向

1. **普通任课教师实施的案例**：从 21% 提到 30%（覆盖配额）。主要靠[实践笔记](../practice-notes/README.md)和 L2/L3 渠道。
2. **非英语原始资料**：从 0 提到 15%。优先日语、韩语、西班牙语、葡萄牙语和中文教研期刊。
3. **长期效果**：优先收录有延迟测验或跨学期追踪的研究。
4. **UNESCO 能力框架空白**：1.2、1.3、2.1、2.3、3.1、5.3（见[对应表](../docs/frameworks/unesco-ai-cft.md)）。
5. **新模型**：2025 年后的模型只有 1 个案例；优先收录使用推理模型的课堂研究，检验 P02、P05 是否仍然成立。
6. **核清 3 条待人工核对**，并联系 8 个案例的作者索取提示词或核对数字（见[作者联络](../docs/author-outreach.md)）。

---

## English summary

**Evidence profile (19 cases)**: 9 RCTs, 3 quasi-experiments; 8 cases score ≥ 4 on the 0–5 evidence scale; 7 measured learning without AI; only 3 were independently evaluated; only 4 were implemented by classroom teachers; 9 used GPT-4-class models and only 1 a 2025-or-later model. The evidence is fairly strong but narrow: mostly higher education, researcher-led and short-term.

**Corrections from re-verification**: ATC-018's guidance emails were sent 1–2 *days* (not weeks) before the exam; ATC-014's title overclaimed "measured" outcomes that were self-reported only; overclaiming summaries in ATC-016–019 were toned down; derived and unsupported figures in ATC-008 and ATC-017 were labelled or removed; 13 cards were missing the required teacher design points. Three items still need manual checking (ATC-001 sample size, ATC-009 usage figures, ATC-014 statistics).

**Screening**: the highest-scoring leads in the pool (88, 85, 82, 82) were all in journals on no recognised list; they are now flagged before deep verification.

**Priorities for 2027-H1**: classroom-teacher cases, non-English sources, long-term outcomes, the six empty UNESCO competencies, and studies using newer models.
