# 参与贡献 Contributing

> English below.

谢谢你愿意帮忙！这个案例库的目标是**真正帮助一线教师做教学设计**，所以最需要的是：真实的实践、准确的数字、诚实的局限。

## 你可以怎么参与

| 我想…… | 怎么做 |
|---|---|
| 推荐一项研究或实践 | [新建 Issue → 推荐案例线索](https://github.com/oMygpt/ai-teaching-cases/issues/new?template=case-lead.yml) |
| 分享我自己课堂里的尝试 | [新建 Issue → 实践笔记投稿](https://github.com/oMygpt/ai-teaching-cases/issues/new?template=practice-note.yml)，或用[在线表单](docs/submission-form.md) |
| 报告错误 | [新建 Issue → 纠错](https://github.com/oMygpt/ai-teaching-cases/issues/new?template=correction.yml) |
| 自己写一张案例卡 | 见下面“写案例卡” |
| 翻译 | 见下面“翻译” |
| 当外部审稿人 | 开一个 Issue 说明你的学段和学科，见 [review-process.md](docs/review-process.md) 第 3 节 |

## 写案例卡

1. 先读 [SCHEMA.md](SCHEMA.md)，特别是第 4 节（标记与页码）和第 6 节（收录门槛）。
2. 复制 [templates/case-template.md](templates/case-template.md) 到 `cases/<学段>/`，文件名 `NNN-国家代码-简短英文.md`，编号接续最大编号。
3. 打开原始出处逐条填写；每个数字写进“关键数字定位”。可以用 `scripts/locate_numbers.py` 帮忙找页码。
4. 运行：
   ```bash
   pip install pyyaml
   python3 scripts/validate_cases.py --strict --index
   ```
5. 按 [核查清单](docs/review-process.md#2-新案例卡核查清单) 自查后提交 PR。

## 翻译

- 案例卡正文用中文写，每张卡都有英文教师速读卡；模式页、工具包有中英文版。
- 欢迎把**教师速读卡和模式页**翻译成其他语言，放在 `translations/<语言代码>/`，文件名与原文相同。
- 机器翻译的初稿必须在顶部标“机器翻译，待母语审校”，经母语者审校后才去掉。见 [translations/README.md](translations/README.md)。

## 写作原则

- 数字、引语和结论**只来自原始出处**；编者自己的判断标【推论】。
- 负面结果、无差异结果照写。
- 不写学生真实姓名；不贴能识别学生身份的截图。
- 有利益关系（如你是工具开发者、论文作者）请在 PR 或 Issue 中说明。

## 许可

- 你贡献的文字内容按 [CC BY 4.0](LICENSE) 发布；脚本按 [MIT](LICENSE-CODE) 发布。
- 引用的第三方原文（如论文附录中的提示词）版权仍属原作者，只能附出处少量引用。

## 致谢

外部审稿人、译者和投稿老师经本人同意后列在这里。

_暂无。_

---

## English

Thank you for helping. The goal is to help classroom teachers design lessons, so we most need real practice, accurate numbers and honest limitations.

- **Suggest a study or practice**: [case lead issue](https://github.com/oMygpt/ai-teaching-cases/issues/new?template=case-lead.yml)
- **Share your own classroom attempt**: [practice note issue](https://github.com/oMygpt/ai-teaching-cases/issues/new?template=practice-note.yml) or the [online form](docs/submission-form.md); any language is welcome.
- **Report an error**: [correction issue](https://github.com/oMygpt/ai-teaching-cases/issues/new?template=correction.yml)
- **Write a case card**: read [SCHEMA.md](SCHEMA.md), copy the template, anchor every number to a page, run `python3 scripts/validate_cases.py --strict --index`, and open a pull request.
- **Translate**: teacher quick cards and pattern pages into your language under `translations/<lang>/`; machine drafts must be labelled until a native speaker reviews them.
- **Review**: volunteer as an external reviewer for your stage and subject.

Text contributions are CC BY 4.0; code is MIT. Quoted third-party material keeps its original copyright.
