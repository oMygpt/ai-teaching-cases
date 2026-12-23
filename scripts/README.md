# scripts 目录说明

案例卡相关脚本依赖 Python 3.9+ 和 PyYAML（`pip install pyyaml`）；采集与初筛脚本只用标准库。共享的字段定义、枚举和证据强度规则都在 `atc_schema.py`，改规范时只改这一处。

## validate_cases.py — 校验

```bash
python3 scripts/validate_cases.py            # 校验全部案例卡、模式页和仓库内相对链接
python3 scripts/validate_cases.py --strict   # 把“待人工核对”也当作错误（发布前用）
python3 scripts/validate_cases.py --links    # 额外联网检查 source_urls
python3 scripts/validate_cases.py --index    # 通过后重新生成 INDEX.md、INDEX.en.md、data/*.json 和 README 统计
```

检查内容（规则详见 [SCHEMA.md](../SCHEMA.md)）：

- **frontmatter**：必填字段齐全；枚举合法；`evidence_detail`、`practicality`、`followup` 子字段齐全；`unesco_cft` 是 15 项能力之一；`stage` 与目录一致；`id` 唯一且与文件名一致。
- **正文**：10 个小节齐全且顺序正确；中英文教师速读卡各 5 行，“试一试”行带 `【出处】/【推论】`（英文 `[Source]/[Inference]`）标记；“给教师的教学设计要点”至少 4 条且每条带标记；“关键数字定位”每条都有页码、表号、小节或豁免说明。写着“待人工核对”的条目只提示，`--strict` 下判为失败。
- **模式页**：必填字段、证据强度取值、引用的案例编号存在、6 个必备小节；英文版需要 `translation_of`。
- **相对链接**：所有 Markdown（`templates/` 除外）中的相对链接都要指向存在的文件；代码块里的链接不检查。

退出码 0 表示全部通过。

## export_index.py / export_data.py — 生成索引和数据集

由 `validate_cases.py --index` 自动调用，也可以单独运行。

- `INDEX.md`：统计、模式列表、快速筛选（免费可复现、证据强度 ≥ 4、撤掉 AI 后测过、任课教师实施、准备量低）、交叉表、分类导航、按学段的完整清单、待复核与回访计划。
- `INDEX.en.md`：英文索引，每个案例附英文速读卡的“What happened”。
- `data/cases.json`、`data/patterns.json`：给网站和外部工具用的结构化数据（不含 Notion 页面 ID）。
- `README.md` / `README.en.md` 中 `<!-- stats:start -->` 与 `<!-- stats:end -->` 之间的统计。

## locate_numbers.py — 给关键数字找页码（编者工具）

```bash
python3 scripts/locate_numbers.py cases/k12/007-....md --source /path/to/paper.pdf
python3 scripts/locate_numbers.py cases/k12/007-....md --source paper.txt --section 实证效果
```

从案例卡指定小节抽取数字，在原文 PDF（需要 `pdftotext`）或文本中找出现的页码，帮助填写“关键数字定位”。找不到的数字要人工核对，不能直接写页码。

## build_site.py / deploy_site_local.sh — 网站

`build_site.py` 生成网站源文件；`deploy_site_local.sh` 是公开仓库 Actions 不可用时的备用发布方式。见 [docs/site.md](../docs/site.md)。

## publish_to_org.sh — 发布到公开仓库

把维护源仓库 `main` 的内容同步到公开仓库 oMygpt/ai-teaching-cases。见 [docs/publishing.md](../docs/publishing.md)。

## GitHub ↔ Notion 同步

见 [docs/notion-sync.md](../docs/notion-sync.md)。

## 自动采集与初筛

Qwen 初筛调用 `/workspace/tools/qwen-llm/qwen_llm.py`（读取环境变量 `DASHSCOPE_API_KEY`）。

| 脚本 | 作用 |
|---|---|
| `fetch_candidates.py` | 按 `sources/feeds.json` 抓取近 N 天内容，规则粗筛、去重、排除已入库案例；OpenAlex 记录附 `venue_quality`，疑似劫持期刊直接排除。输出 `candidates/raw/YYYY-MM-DD.jsonl` |
| `screen_candidates.py` | Qwen 两级漏斗：第一级 pass/fail；第二级输出教学启发分 `score`，并抽取 `design`、`sample_n`、`outcome_types`、`tested_without_ai`、`implementer`、`subject_area`，脚本按 SCHEMA.md §5 计算 `evidence_score`（0–5）。期刊待人工核查时标 `venue_check` |
| `run_intake_pipeline.py` | 串联以上两步，更新 `candidates/pool.jsonl` 与 `candidates/POOL.md`；已写成案例卡的线索自动标“已升级入库” |
| `enrich_venue_quality.py` | 给 v3 之前进入线索池的条目回填期刊质量和原文语言（一次性） |

```bash
python3 scripts/run_intake_pipeline.py --days 30 --max-screen 70
python3 scripts/run_intake_pipeline.py --skip-fetch --skip-screen   # 只重建 POOL.md
```

### 期刊质量分档（OpenAlex `primary_location.source`）

| 分档 | 条件 | 处理 |
|---|---|---|
| 疑似劫持 | `is_suspected_hijacked` 为真 | 粗筛直接排除 |
| 已收录 | `is_core`、`is_in_doaj` 为真，或 `listed_in` 非空 | 正常 |
| 预印本/仓储 | `source.type` 为 repository | 正常，案例卡中注明未经同行评审 |
| 待人工核查 | 期刊或会议，但不在以上任何名单 | POOL.md 标 ⚠；深核前先确认期刊（编委、审稿流程、是否在本国认可名单） |
| 未知 | 没有 OpenAlex 期刊信息（RSS、机构博客等） | 按信源等级判断 |

### 覆盖配额（POOL.md）

学段、视角、地区、结果方向、对照证据之外，v3 增加：

- **普通任课教师实施** ≥ 30%（`implementer` 为“任课教师”或“研究团队设计、教师实施”）
- **非英语原始资料** ≥ 15%（案例卡 `source_language`）
- **单一学科** ≤ 30%（`subject_area`）
- **撤掉 AI 后测过**：只统计，不设目标
