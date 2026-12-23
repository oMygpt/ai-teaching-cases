#!/usr/bin/env python3
"""根据 cases/ 与 patterns/ 生成 INDEX.md（中文）、INDEX.en.md（英文），并刷新 README 中的统计块。

生成内容：
  - 总览统计、模式列表
  - 快速筛选：免费工具即可复现、证据强度 ≥ 4、撤掉 AI 后测过、由任课教师实施
  - 多维交叉表与分类导航（AI 角色特性、视角、研究设计、落地形态、标准化学科）
  - 按学段的完整清单（含证据强度、实施时间、覆盖面）
  - 待复核条目与回访到期提醒
README.md / README.en.md 中 <!-- stats:start --> 与 <!-- stats:end --> 之间的内容会被替换。

用法：python3 scripts/export_index.py
"""
from __future__ import annotations

import datetime as dt
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import atc_schema as S  # noqa: E402

INDEX = S.ROOT / "INDEX.md"
INDEX_EN = S.ROOT / "INDEX.en.md"
TODAY = dt.date.today()  # 仅用于兼容；生成内容使用 AS_OF（见 atc_schema.data_as_of）
AS_OF = TODAY


def cell(v) -> str:
    if isinstance(v, list):
        v = "、".join(str(x) for x in v)
    return str(v if v is not None else "").replace("|", "\\|").replace("\n", " ")


def link(c, text=None) -> str:
    return f"[{text or c['id']}]({c['_path']})"


def ids(cs) -> str:
    return "、".join(link(c) for c in cs) or "—"


def locks(n: int) -> str:
    return "●" * n + "○" * (5 - n)


def stats(cases, pats):
    countries = Counter(c.get("country_region") for c in cases)
    return {
        "n": len(cases), "patterns": len(pats),
        # 跨国开放课程等不计入国家数
        "countries": sum(1 for k in countries if k and not str(k).startswith("跨国")),
        "multinational": sum(v for k, v in countries.items() if k and str(k).startswith("跨国")),
        "stage": {s: sum(1 for c in cases if c.get("stage") == s) for s, _ in S.STAGES},
        "rct": sum(1 for c in cases if c.get("evidence_level") == "随机对照试验（RCT）"),
        "free": sum(1 for c in cases if (c.get("practicality") or {}).get("cost_access") == "免费工具即可复现"),
        "pending": sum(1 for c in cases if c.get("status") == "待复核"),
        "country_list": countries,
    }


def table_header(extra=False):
    return [
        "| 编号 | 标题 | 学段 | 学科 | AI 角色特性 | 研究设计 | 证据强度 | 国家/地区 |",
        "|---|---|---|---|---|---|---|---|",
    ]


def row(c):
    return (f"| {link(c)} | {cell(c.get('title'))} | {cell(c.get('stage'))} | {cell(c.get('subject_area'))} | "
            f"{cell(c.get('ai_role'))} | {cell(c.get('evidence_level'))} | {locks(c['_evidence_score'])} {c['_evidence_score']} | "
            f"{cell(c.get('country_region'))} |")


def build_zh(cases, pats) -> str:
    st = stats(cases, pats)
    L = [
        "# 案例索引",
        "",
        "> 本文件由 `python3 scripts/export_index.py` 自动生成，请勿手工编辑。字段定义见 [SCHEMA.md](SCHEMA.md)。English version: [INDEX.en.md](INDEX.en.md)。",
        "",
        f"- 案例总数：**{st['n']}**（随机对照试验 {st['rct']} 条）；模式页 **{st['patterns']}** 个",
        "- 学段分布：" + "、".join(f"{k} {v}" for k, v in st["stage"].items()),
        f"- 覆盖国家/地区：**{st['countries']}** 个（" + "、".join(f"{k} {v}" for k, v in sorted(st["country_list"].items())) + "）",
        f"- 用免费工具即可复现：{st['free']} 条；待复核：{st['pending']} 条",
        "- **证据强度**（0–5，●越多越可靠）是编者的启发式评分，算法见 [SCHEMA.md 第 5 节](SCHEMA.md#5-证据强度05编者启发式评分)。",
        "",
    ]
    if pats:
        L += ["## 教学模式（跨案例综合）", "", "| 编号 | 模式 | 证据强度 | 支撑案例 | 反例或限制 |", "|---|---|---|---|---|"]
        byid = {c["id"]: c for c in cases}
        for p in pats:
            L.append(f"| [{p['id']}]({p['_path']}) | {cell(p.get('title'))} | {cell(p.get('evidence_strength'))} | "
                     f"{ids([byid[i] for i in p.get('cases') or [] if i in byid])} | "
                     f"{ids([byid[i] for i in p.get('counter_cases') or [] if i in byid])} |")
        L += ["", "证据冲突与研究空白见 [patterns/open-questions.md](patterns/open-questions.md)。", ""]

    L += ["## 快速筛选", ""]
    filters = [
        ("用免费工具即可复现", lambda c: (c.get("practicality") or {}).get("cost_access") == "免费工具即可复现"),
        ("证据强度 ≥ 4", lambda c: c["_evidence_score"] >= 4),
        ("在不能用 AI 的条件下测过学习效果", lambda c: (c.get("evidence_detail") or {}).get("tested_without_ai") == "是"),
        ("由任课教师实施（含研究团队设计、教师实施）", lambda c: (c.get("evidence_detail") or {}).get("implementer") in ("任课教师", "研究团队设计、教师实施")),
        ("教师准备量低", lambda c: (c.get("practicality") or {}).get("teacher_prep") == "低"),
    ]
    L += ["| 条件 | 数量 | 案例 |", "|---|---|---|"]
    for name, pred in filters:
        sub = [c for c in cases if pred(c)]
        L.append(f"| {name} | {len(sub)} | {ids(sub)} |")

    L += ["", "## 多维交叉表", ""]
    for title, field, values in (("学段 × AI 角色特性", "ai_role", S.AI_ROLES), ("学段 × 研究设计", "evidence_level", S.EVIDENCE),
                                 ("学段 × 教/学视角", "perspective", S.PERSPECTIVES), ("学段 × 标准化学科", "subject_area", S.SUBJECT_AREAS)):
        L += [f"### {title}", "", "| 学段 | " + " | ".join(values) + " | 合计 |", "|---|" + "---|" * (len(values) + 1)]
        for stage, _ in S.STAGES:
            r = [sum(1 for c in cases if c.get("stage") == stage and c.get(field) == v) for v in values]
            L.append(f"| {stage} | " + " | ".join(str(x) for x in r) + f" | {sum(r)} |")
        tot = [sum(1 for c in cases if c.get(field) == v) for v in values]
        L += ["| **合计** | " + " | ".join(f"**{x}**" for x in tot) + f" | **{len(cases)}** |", ""]

    for title, field, values in (("按 AI 角色特性分类", "ai_role", S.AI_ROLES), ("按标准化学科分类", "subject_area", S.SUBJECT_AREAS),
                                 ("按研究设计分类", "evidence_level", S.EVIDENCE), ("按落地形态分类", "deployment_mode", S.DEPLOY),
                                 ("按教/学视角分类", "perspective", S.PERSPECTIVES)):
        L += [f"## {title}", "", "| 类别 | 数量 | 案例 |", "|---|---|---|"]
        for v in values:
            sub = [c for c in cases if c.get(field) == v]
            if sub:
                L.append(f"| {v} | {len(sub)} | {ids(sub)} |")
        L.append("")

    for stage, _ in S.STAGES:
        sub = [c for c in cases if c.get("stage") == stage]
        L += [f"## 按学段分类：{stage}（{len(sub)}）", ""]
        if not sub:
            L += ["（暂无）", ""]
            continue
        L += ["| 编号 | 标题 | 视角 | 学科 | 研究设计 | 证据强度 | 免费可复现 | 国家/地区 | 实施时间 | 覆盖面 |",
              "|---|---|---|---|---|---|---|---|---|---|"]
        for c in sub:
            pr = c.get("practicality") or {}
            L.append(f"| {link(c)} | {cell(c.get('title'))} | {cell(c.get('perspective'))} | {cell(c.get('subject_area'))} | "
                     f"{cell(c.get('evidence_level'))} | {c['_evidence_score']} | {'是' if pr.get('cost_access') == '免费工具即可复现' else '否'} | "
                     f"{cell(c.get('country_region'))} | {cell(c.get('time_window'))} | {cell(c.get('scale_coverage'))} |")
        L.append("")

    pending = [c for c in cases if c.get("status") == "待复核"]
    L += ["## 待复核", "", "这些案例的部分数字暂时无法在原文中重新确认，详见各卡“关键数字定位”中标“待人工核对”的条目。", ""]
    L += [f"- {link(c)} {cell(c.get('title'))[:40]}…" for c in pending] or ["（无）"]
    due = sorted(((S.followup_due(c), c) for c in cases), key=lambda x: (x[0] or dt.date.max))
    L += ["", "## 回访计划", "", "每条案例在核实或上次回访一年后回访一次，确认这个做法是否还在使用。", "",
          "| 编号 | 回访状态 | 到期日 |", "|---|---|---|"]
    for d, c in due:
        flag = "（已到期）" if d and d <= AS_OF else ""
        L.append(f"| {link(c)} | {(c.get('followup') or {}).get('status', '')} | {d}{flag} |")
    L += ["", f"_数据截至：{AS_OF.isoformat()}_", ""]
    return "\n".join(L)


def build_en(cases, pats) -> str:
    st = stats(cases, pats)
    L = [
        "# Case Index (English)",
        "",
        "> Generated by `python3 scripts/export_index.py`; do not edit by hand. Each case file opens with a Chinese and an English **Teacher Quick Card**; the full case write-up below the cards is in Chinese. 中文索引：[INDEX.md](INDEX.md)",
        "",
        f"- **{st['n']}** verified cases ({st['rct']} randomised controlled trials) from **{st['countries']}** countries/regions; **{st['patterns']}** cross-case patterns",
        "- By stage: " + ", ".join(f"{S.en(k)} {v}" for k, v in st["stage"].items()),
        f"- Replicable with free tools: {st['free']}",
        "- **Evidence strength** (0–5) is a curator heuristic, not an official rating. See [SCHEMA.md §5](SCHEMA.md).",
        "",
    ]
    if pats:
        L += ["## Teaching patterns", "", "| ID | Pattern | Evidence | Supporting cases |", "|---|---|---|---|"]
        for p in pats:
            en_path = p["_path"].replace(".md", ".en.md")
            target = en_path if (S.ROOT / en_path).exists() else p["_path"]
            L.append(f"| [{p['id']}]({target}) | {cell(p.get('title_en'))} | {S.en(p.get('evidence_strength'))} | {', '.join(p.get('cases') or [])} |")
        L.append("")
    L += ["## All cases", "", "| ID | Title | Stage | Subject | Country | Design | Strength | Free tools | What happened |",
          "|---|---|---|---|---|---|---|---|---|"]
    for c in cases:
        qc = S.quick_card(c["_body"], "en")
        pr = c.get("practicality") or {}
        L.append(f"| {link(c)} | {cell(c.get('title_en'))} | {S.en(c.get('stage'))} | {S.en(c.get('subject_area'))} | "
                 f"{S.country_en(c.get('country_region'))} | {S.en(c.get('evidence_level'))} | {c['_evidence_score']} | "
                 f"{'Yes' if pr.get('cost_access') == '免费工具即可复现' else 'No'} | {cell(qc.get('What happened', ''))} |")
    L += ["", f"_Data as of: {AS_OF.isoformat()}_", ""]
    return "\n".join(L)


def refresh_readme(path: Path, text: str, marker: str = "stats"):
    """替换文件中 <!-- {marker}:start --> 与 <!-- {marker}:end --> 之间的内容。"""
    if not path.exists():
        return
    src = path.read_text(encoding="utf-8")
    start, end = f"<!-- {marker}:start -->", f"<!-- {marker}:end -->"
    new = re.sub(re.escape(start) + r".*?" + re.escape(end), lambda m: f"{start}\n{text}\n{end}", src, flags=re.S)
    if new != src:
        path.write_text(new, encoding="utf-8")
        print(f"已刷新 {path.relative_to(S.ROOT)} 的 {marker} 块")


CFT_DOC = S.ROOT / "docs" / "frameworks" / "unesco-ai-cft.md"


def cft_table(cases) -> str:
    """UNESCO 教师 AI 能力框架 15 项能力 × 案例的覆盖表（链接相对 docs/frameworks/）。"""
    by = {k: [] for k in S.UNESCO_CFT}
    for c in cases:
        for u in c.get("unesco_cft") or []:
            by.setdefault(u, []).append(c)
    L = [f"_自动生成，{len(cases)} 个案例，数据截至 {AS_OF.isoformat()}_", "", "| 能力 | 案例数 | 案例 |", "|---|---|---|"]
    for k in S.UNESCO_CFT:
        cs = sorted(by.get(k, []), key=lambda c: c["id"])
        links = "、".join(f"[{c['id']}](../../{c['_path']})" for c in cs) or "—"
        L.append(f"| {k} | {len(cs)} | {links} |")
    return "\n".join(L)


def main() -> None:
    global AS_OF
    cases, pats = S.load_cases(), S.load_patterns()
    AS_OF = S.data_as_of(cases, pats)
    INDEX.write_text(build_zh(cases, pats), encoding="utf-8")
    INDEX_EN.write_text(build_en(cases, pats), encoding="utf-8")
    st = stats(cases, pats)
    top = "、".join(f"{k}" for k, _ in st["country_list"].most_common())
    refresh_readme(S.ROOT / "README.md",
                   f"目前收录 **{st['n']}** 个案例（其中随机对照试验 {st['rct']} 个）、**{st['patterns']}** 个教学模式，覆盖 **{st['countries']}** 个国家/地区"
                   + (f"和 {st['multinational']} 个跨国项目" if st["multinational"] else "") + f"（{top}）。"
                   f"学段分布：" + "、".join(f"{k} {v}" for k, v in st["stage"].items()) + f"。{st['free']} 个案例用免费工具即可复现。")
    refresh_readme(S.ROOT / "README.en.md",
                   f"**{st['n']}** verified cases ({st['rct']} randomised controlled trials) and **{st['patterns']}** teaching patterns, covering "
                   f"**{st['countries']}** countries/regions" + (f" plus {st['multinational']} multinational programme" if st["multinational"] else "") + ". By stage: " + ", ".join(f"{S.en(k)} {v}" for k, v in st["stage"].items())
                   + f". {st['free']} cases can be replicated with free tools.")
    refresh_readme(CFT_DOC, cft_table(cases), marker="cft")
    print(f"已生成 INDEX.md 与 INDEX.en.md（{len(cases)} 个案例，{len(pats)} 个模式）")


if __name__ == "__main__":
    main()
