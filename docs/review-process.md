# 审核、更正与更新流程

> English summary at the end.

## 1. 节奏目标

| 产出 | 目标 | 说明 |
|---|---|---|
| 深核案例卡 | 每周 2–4 个 | 从 [POOL.md](../candidates/POOL.md) 高分候选中选，优先补[覆盖配额](../scripts/README.md#覆盖配额poolmd)缺口 |
| 模式页 | 每月 1 个新模式或 1 次大修 | 新案例改变了已有模式的证据强度或边界时，大修 |
| 研究速递 | 每月 2–4 篇 | 见 [research-digest/](../research-digest/README.md) |
| 实践笔记 | 收到后 2 周内回复投稿人 | 见 [practice-notes/](../practice-notes/README.md) |
| 通讯 | 每月 1 期 | 见 [newsletter/](../newsletter/) |
| 证据报告 | 每半年 1 份 | 见 [reports/](../reports/) |
| 年度回访 | 每张案例卡入库满 1 年 | 见第 5 节 |

【推论】质量优先于数量：宁可一周只核 1 个案例，也不放过一个没核对的数字。

## 2. 新案例卡核查清单

写完一张案例卡、提交 PR 前逐条确认：

- [ ] 打开了**原始出处**（论文全文、官方报告），不是新闻稿或二手转述。
- [ ] 期刊不是疑似劫持期刊；POOL.md 标 ⚠ 的期刊已人工确认（编委、审稿流程、是否在本国认可名单），并在核查记录中写明。
- [ ] 每个数字都能在原文找到，并写进“关键数字定位”（PDF 页码、表号或网页小节）。原文没有直接写、由编者计算的数字，标“原文未直接写出”并写出算法。
- [ ] 教师速读卡和“给教师的教学设计要点”中，每一句都标了【出处】或【推论】。
- [ ] 推论没有写成结论：避免“证明”“规律”“黄金法则”等说法，除非原文就这么说。
- [ ] 标题不夸大：只有自评数据时，标题写“自评显示”，不写“实测”。
- [ ] 局限小节写了原文作者自己承认的局限，也写了编者看到的局限（标【推论】）。
- [ ] 结果方向如实：负向、无差异、混合结果照写，不挑好的说。
- [ ] `python3 scripts/validate_cases.py --strict` 通过（发布前不允许“待人工核对”）。
- [ ] 如果新案例支持或反驳某个模式，同时更新那个模式页的证据表。

## 3. 外部审稿人

【推论】编者团队规模小，同一个人写、同一个人核，容易漏错。建议：

- 每个学段请 1–2 位**外部审稿人**（一线教师、教研员或教育研究者），每月抽审 2 张新案例卡和 1 个模式页。
- 审稿人看三件事：数字是否和原文一致；推论是否合理、有没有过度概括；对老师是否真的有用。
- 审稿意见写在 PR 评论中；审稿人姓名经同意后列在 [CONTRIBUTING.md](../CONTRIBUTING.md) 的致谢名单里。
- 审稿人与被审案例有利益关系（如是原研究作者）时回避。

## 4. 更正

- 任何人都可以通过 [纠错 Issue](https://github.com/oMygpt/ai-teaching-cases/issues/new?template=correction.yml) 报告错误。
- **7 天内**回复；确认有误的，**14 天内**改正。
- 改正后在该卡“原始出处与核查记录”中加一行：`更正（YYYY-MM-DD）：原写……，改为……，依据……，感谢……指出。` 不悄悄改。
- 影响结论的更正（如效果方向写反、关键数字错误），同时检查引用了该案例的模式页，并在下一期通讯中说明。
- 原作者指出的错误优先处理；如果编者与原作者对原文的理解不同，两种说法都写进核查记录。

## 5. 年度回访

AI 工具和模型更新很快，一年前的结论可能已经过时（见[开放问题 Q7](../patterns/open-questions.md)）。每张案例卡入库满一年，按下面的步骤回访一次，结果写进 `followup` 字段：

1. **后续研究**：在 OpenAlex / Google Scholar 查原研究的被引文献，找到同一团队的后续研究、重复研究或反驳。
2. **项目现状**：项目或工具还在运行吗？规模扩大了还是停了？（查项目网站、机构新闻。）
3. **模型变化**：原研究用的模型是否已经下线？换新模型后结论可能变化吗？
4. **原作者**：如果有联系方式，可以发一封简短邮件问后续（模板见 [author-outreach.md](author-outreach.md)）。
5. **更新**：`followup.status` 改为 `已回访，无变化` / `已回访，有后续研究` / `已回访，项目已停止`，写 `last_checked` 和一句 `note`；有实质变化时更新正文并记在核查记录中。

INDEX.md 的“回访计划”列出了每张卡的回访到期日。

## 6. 模式页的证据强度

每次新增或修改模式，按 [patterns/README.md](../patterns/README.md) 的定义重新评估“较强 / 中等 / 初步”。证据强度只能因为**新证据**而改变，不能因为“这个做法很有道理”而上调。

---

## English summary

- **Targets**: 2–4 verified case cards a week; one new or substantially revised pattern a month; research digests 2–4 a month; reply to practice notes within two weeks; a monthly newsletter; a half-yearly evidence report.
- **Verification checklist**: original source opened; venue checked; every number anchored to a page, table or section; every teacher-facing sentence marked [Source] or [Inference]; no overclaiming in titles or summaries; negative and null results reported; `validate_cases.py --strict` passes; related patterns updated.
- **External reviewers**: one or two per stage, auditing two cards and one pattern each month; conflicts of interest declared.
- **Corrections**: reply within 7 days, fix within 14; every correction is logged on the card, never silently changed; corrections that change conclusions are announced in the newsletter.
- **Annual follow-up**: one year after inclusion, check follow-up studies, project status, model changes and (optionally) contact authors; record the outcome in `followup`.
