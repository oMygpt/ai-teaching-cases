# 开放数据 Open data

由 `python3 scripts/validate_cases.py --index` 从案例卡和模式页自动生成，**不要手工修改**。

| 文件 | 内容 |
|---|---|
| `cases.json` | 每个案例一条：frontmatter 全部结构化字段（不含 Notion 页面 ID）、`evidence_score`（0–5，规则见 [SCHEMA.md §5](../SCHEMA.md)）、中英文教师速读卡 `quick_card_zh` / `quick_card_en`、回访到期日 `followup_due`、文件路径与 GitHub 链接，以及常用字段的英文译名 `en` |
| `patterns.json` | 每个模式一条：frontmatter 字段、路径与链接 |

许可：CC BY 4.0（见 [LICENSE](../LICENSE)）。引用方式见 [CITATION.cff](../CITATION.cff)。

```python
import json, urllib.request
url = "https://raw.githubusercontent.com/oMygpt/ai-teaching-cases/main/data/cases.json"
cases = json.load(urllib.request.urlopen(url))["cases"]
strong = [c["id"] for c in cases if c["evidence_score"] >= 4 and c["evidence_detail"]["tested_without_ai"] == "是"]
```

---

Generated automatically from the case cards and pattern pages; do not edit by hand. `cases.json` holds every structured field, the computed evidence score (0–5), both teacher quick cards, the follow-up due date, paths, links and English labels (`en`). Licence: CC BY 4.0.
