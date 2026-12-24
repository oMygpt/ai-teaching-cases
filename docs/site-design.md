# 网站设计：一个给教师同行看的案例库应该有什么

> 2026-12-24 · 编者整理。English summary at the end.

## 1. 依据

我们参考了三类成熟的教师资源，以及近两年关于教师用 AI 的调查：

| 参考 | 值得借鉴的做法 |
|---|---|
| EEF《教与学工具包》（英国教育基金会） | 每个条目都把**效果、成本、证据强度**三件事并排放在最上面，证据强度用锁形图标表示，一眼能比较 |
| 哈佛 metaLAB「AI Pedagogy Project」 | 两大块：**入门指南**（零基础教程 + 资源）和**作业/活动库**（可按学科、技能、工具、主题筛选），作业来自全球老师 |
| 悉尼大学“两轨评估”（two-lane approach） | 把评估分成“安全轨”（考试、口试等，检验学会了没有）和“开放轨”（允许用 AI 的学习型任务），给老师一个清楚的作业改造框架 |
| Gallup / 沃尔顿家族基金会教师调查（2025，2,232 名美国公立中小学教师） | 每周用 AI 的老师自报每周省 5.9 小时；但只有 19% 的老师说学校有 AI 政策，68% 在 2024–25 学年没有参加过学校或学区提供的 AI 培训，自学的（52%）多于接受学校培训的（31%）；有政策的学校省时更多（每周 2.3 小时 vs 1.7 小时） |
| RAND 美国教育者调查（2025） | AI 使用增长很快，但学校的指引和培训跟不上；只有 34% 的教师说学校或学区有与学术诚信相关的 AI 政策；八成以上学生说老师没有明确教过怎么用 AI 做功课；建议培训讲清 AI 是补充学习而不是替代学习 |

【推论】由此看，老师最缺的不只是“案例”，还有**怎么开始**、**学校层面的规则**（课程 AI 使用说明、家长沟通、评价改造）和**教研组能直接拿去用的培训材料**。

## 2. 老师来这里想做什么

| 老师的问题 | 网站应该提供 |
|---|---|
| “我没怎么用过 AI，从哪儿开始？” | 按角色的**入门路径**；30 分钟就能读完、试完的最小起步 |
| “有没有我这个学科、这个学段的例子？” | **按学科、学段、用途**的专题页；可筛选的案例浏览 |
| “这个结论靠谱吗？” | 每个案例顶部的**速览**（证据强度、是否撤掉 AI 测过、成本、谁实施）；**怎么读懂证据**的说明；术语表 |
| “明天上课能直接用什么？” | 工具包：提示词、学生指导语、清单、量规、教案 |
| “学校/课程的规矩怎么定？” | 课程 AI 使用说明模板、家长信、作业与评价改造指南、选型清单 |
| “怎么带同事一起做？” | 教研工作坊包（议程、材料、讨论题） |
| “别人在哪儿翻过车？” | **避坑清单**：所有案例“最大的坑”汇总 |
| “这个网站是谁做的、可信吗、有什么新内容？” | 关于我们（方法、利益声明、隐私）、更新记录、纠错渠道 |

## 3. 现状与缺口（2026-12-24 之前）

| 内容 | 之前 | 本次补充 |
|---|---|---|
| 案例卡 + 中英文速读卡 | ✅ 19 个 | — |
| 可筛选的案例浏览 | ✅ | 卡片上加成本、准备量标识 |
| 教学模式 / 开放问题 | ✅ 6 个 | 模式页链接到新工具 |
| 工具包 | ✅ 10 份（偏提示词与清单） | ➕ 课程 AI 使用说明、家长信、AI 素养第一课、作业与评价改造、教研工作坊包、选型清单 |
| 网站首页 | ⚠️ 直接用仓库 README，面向维护者 | ➕ 面向老师的首页：按需求进入、模式、最新案例 |
| 入门路径 | ❌ | ➕ 按角色的“从这里开始” |
| 专题页（学科 / 学段 / 用途） | ❌ | ➕ 自动生成，每页列案例、相关模式与工具 |
| 证据解读、术语表、常见问题 | ❌ | ➕ |
| 避坑清单 | ❌ | ➕ 自动汇总 |
| 案例页之间的关联 | ❌ | ➕ 每张案例卡底部：相关模式、相关工具、其他语言、引用方式、纠错 |
| 标签浏览 | ❌（卡片有 tags 但没用上） | ➕ 标签页 |
| 关于我们 / 隐私 / 更新记录 | ❌ | ➕ |
| 打印 | ⚠️ 打印效果未处理 | ➕ 打印样式：隐藏导航，可直接“打印 / 存为 PDF” |
| 社区交流 | ❌ | 暂不做：需要有人维护。建议以后在公开仓库开 GitHub Discussions |
| 视频、播客 | ❌ | 暂不做 |

## 4. 信息架构

```
首页（老师入口）
├── 从这里开始（按角色）
├── 找案例：案例浏览 · 按学科 · 按学段 · 按用途 · 标签 · 案例索引
├── 教学模式（6 个）· 开放问题 · 避坑清单
├── 工具包
│   ├── 上课用：提示词、学生指导语、AI 素养第一课
│   ├── 定规矩：课程 AI 使用说明、家长信、作业与评价改造、选型清单
│   └── 教研用：工作坊包、量规、对话记录抽查、AI 助教盲评
├── 读懂证据：怎么读懂证据 · 术语表 · 常见问题
├── 参与：实践笔记 · 推荐线索 · 纠错 · 翻译
├── 通讯与报告 · 更新记录
├── English
└── 关于：我们是谁、方法、案例卡规范、审核与更正、UNESCO 对应、开放数据、隐私
```

## 5. 设计原则

1. **先给结论，再给证据**：每页最上面是老师最需要的一两句话，细节往下放。
2. **任何建议都能追溯**：工具包里依据案例的部分链接到案例，编者自己的设计标【编者改编】。
3. **把“撤掉 AI 测过没有”放在显眼处**：这是本库最重要的证据信号（见模式 P05）。
4. **低门槛**：不需要 GitHub 账号就能读、用、投稿；可以打印。
5. **单一数据源**：网站全部由仓库内容生成，专题页、避坑清单、相关链接都由脚本从案例数据自动生成，不手工维护。
6. **不追踪读者**：不放统计脚本和广告。

## 参考来源

- EEF Teaching and Learning Toolkit：https://educationendowmentfoundation.org.uk/news/updates-ten-strands-toolkit ；https://researchschool.org.uk/bradford/news/exploring-the-toolkit-impact-evidence-strength-and-cost
- metaLAB (at) Harvard, AI Pedagogy Project：https://metalab.harvard.edu/p/ai-pedagogy-project ；https://www.brandeis.edu/ai-task-force/ai-literacy/ai-teaching-learning/assignments.html
- University of Sydney, two-lane approach：https://www.sydney.edu.au/news-opinion/news/2024/11/27/university-of-sydney-ai-assessment-policy.html ；https://educational-innovation.sydney.edu.au/teaching@sydney/?p=21264
- Gallup & Walton Family Foundation (2025), *Teaching for Tomorrow: Unlocking Six Weeks a Year With AI*：https://static.waltonfamilyfoundation.org/df/fb/eba12807470a9402d7433cc47dba/teaching-for-tomorrow-unlocking-six-weeks-a-year-with-ai-report.pdf ；https://news.gallup.com/poll/691967/three-teachers-weekly-saving-time.aspx
- RAND (2025), *AI Use in Schools Is Quickly Increasing but Guidance Lags Behind*：https://www.rand.org/pubs/research_reports/RRA4180-1.html

以上数字已于 2026-12-24 对照原文核对：Gallup/沃尔顿的 19%、68%、2.3 vs 1.7 小时见报告 PDF；5.9 小时见 Gallup 页面；RAND 的 34%、80% 和“补充而非替代”见 RAND 报告页的 Key Takeaways 与 Recommendations。

---

## English summary

Benchmarks (the EEF Toolkit, Harvard metaLAB's AI Pedagogy Project, Sydney's two-lane assessment) and teacher surveys (Gallup/Walton 2025: only 19% of teachers report a school AI policy and 68% no school-provided training; RAND 2025: guidance lags use) suggest teachers need more than cases: a way to start, school-level rules, and ready-made PD materials. This release adds a teacher-facing home page, role-based starting paths, auto-generated topic pages by subject, stage and use, a pitfall digest, evidence-reading guide, glossary and FAQ, cross-links on every case, tags, print styles, an About page, and six new toolkit items (course AI-use statement, parent letter, first AI-literacy lesson, assessment redesign guide, PD workshop kit, tool selection checklist).
