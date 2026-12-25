#!/usr/bin/env python3
"""把仓库内容整理成 MkDocs 网站源文件（_site_src/）并生成带导航的配置 mkdocs.gen.yml。

做的事：
  - 复制 README、索引、案例卡、模式页、工具包、指南、实践笔记、研究速递、多语言版本和部分 docs/ 到 _site_src/；
  - 网站首页来自 web/home.md、web/home.en.md（只用于网站）；README.md → overview.md（项目概览），
    INDEX.md → cases-index.md，英文版放在 en/ 下；
  - 重写相对链接：目标也在网站里就改成网站内的相对路径；不在网站里（脚本、表单 .yml 等）就改成 GitHub 链接；
    指向本网站的绝对链接（https://omygpt.github.io/ai-teaching-cases/…）改成相对链接，便于本地预览和严格校验；
  - 在每张案例卡标题下插入“案例速览”表，在卡片末尾插入“相关内容”（模式、工具、其他语言、专题、引用、纠错），
    并把速读卡“效果如何”写进页面描述；
  - 生成案例浏览页、专题页（按学科、学段、AI 用途）、避坑清单、标签页，以及首页上的统计、学科入口和最新案例；
  - 写出 mkdocs.gen.yml（INHERIT: mkdocs.yml，再加上导航）。

用法：
  python3 scripts/build_site.py
  mkdocs build -f mkdocs.gen.yml --strict     # 输出到 site/
  mkdocs serve -f mkdocs.gen.yml              # 本地预览
"""
from __future__ import annotations

import json
import os
import posixpath
import re
import shutil
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
import atc_schema as S  # noqa: E402

ROOT = S.ROOT
OUT = ROOT / "_site_src"
GEN_CFG = ROOT / "mkdocs.gen.yml"
REPO_URL = "https://github.com/oMygpt/ai-teaching-cases"
SITE_URL = "https://omygpt.github.io/ai-teaching-cases/"

# 进入网站的目录与单个文件（相对仓库根目录）
INCLUDE_DIRS = ["cases", "patterns", "toolkit", "model-eval", "guides", "practice-notes", "research-digest", "translations",
                "docs/frameworks", "newsletter", "reports"]
INCLUDE_FILES = ["SCHEMA.md", "CONTRIBUTING.md", "CHANGELOG.md", "docs/about.md", "docs/review-process.md",
                 "docs/author-outreach.md", "docs/submission-form.md", "docs/site.md", "docs/site-design.md",
                 "docs/publishing.md", "data/README.md"]
RENAME = {"README.md": "overview.md", "README.en.md": "en/overview.md",
          "INDEX.md": "cases-index.md", "INDEX.en.md": "en/cases-index.md"}
# 只用于网站的页面模板：链接已经是网站内路径，不做重写
WEB_TEMPLATES = {"web/home.md": "index.md", "web/home.en.md": "en/index.md"}

# 专题页的英文短名（用作文件名）
SUBJECT_SLUG = {"数学": "math", "自然科学": "science", "计算机与编程": "computing", "医学与健康": "medicine",
                "语言与读写": "language", "社会科学与经管": "social-sciences", "艺术": "arts",
                "教师教育": "teacher-education", "跨学科或通用": "general"}
ROLE_SLUG = {"苏格拉底式导师": "socratic-tutor", "反馈与批改助手": "feedback", "备课与教学设计助手": "lesson-planning",
             "助教与答疑分流": "teaching-assistant", "情景模拟与角色扮演": "simulation",
             "个性化练习与自学伴侣": "practice-companion", "课堂协作与探究脚手架": "collaboration"}
STAGE_SLUG = {s: d for s, d in S.STAGES}
LANG_NAMES = {"es": "Español", "tr": "Türkçe", "ja": "日本語", "en": "English", "fr": "Français", "pt": "Português"}
# 工具包导航分组（按路径前缀，先匹配先得）
TOOLKIT_GROUPS = [
    ("提示词库", ["toolkit/prompt-library/"]),
    ("上课用", ["toolkit/lessons/", "toolkit/student-guidance/", "toolkit/prompts/"]),
    ("定规矩", ["toolkit/policies/", "toolkit/assessment/", "toolkit/communication/", "toolkit/checklists/choosing"]),
    ("上线与教研", ["toolkit/checklists/", "toolkit/pd/", "toolkit/rubrics/", "toolkit/process/"]),
]
ID_LIST_RE = re.compile(r"ATC-(\d{3})((?:\s*[、,，/]\s*(?:ATC-)?\d{3})*)")
STATIC = ["data/cases.json", "data/patterns.json", "LICENSE", "LICENSE-CODE", "CITATION.cff"]

LINK_RE = re.compile(r"(!?\[[^\]]*\]\()([^)\s]+)((?:\s+\"[^\"]*\")?\))")
FENCE_RE = re.compile(r"^\s*```")


PROMPT_DIR = "toolkit/prompt-library"


def anchor(heading: str) -> str:
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def load_prompts() -> list[dict]:
    """把提示词库的 Markdown 解析成结构化数据，供网站的“提示词速查”页使用。Markdown 是唯一数据源。"""
    out = []
    for path in sorted((ROOT / PROMPT_DIR).glob("0*.md")):
        text = path.read_text(encoding="utf-8")
        category = re.sub(r"^[①-⑳]\s*", "", first_h1(text))
        for sec in re.split(r"(?m)^(?=## PL-)", text)[1:]:
            head = sec.split("\n", 1)[0][3:].strip()
            pid, title = head.split(" ", 1)
            meta = re.search(r"^- \*\*谁用\*\*：(.+)$", sec, re.M)
            if not meta:
                raise SystemExit(f"{path.name} {pid}：缺少“- **谁用**：…”一行")
            fields = dict(who="", fit="", source="")
            for i, part in enumerate(re.split(r" ?· \*\*(?=适用|来源)", meta.group(1))):
                label, sep, value = part.partition("**：")
                key = "who" if i == 0 else {"适用": "fit", "来源": "source"}[label]
                value = part if i == 0 else value
                fields[key] = re.sub(r"\[([^\]]+)\]\([^)]+\)|\*\*", lambda m: m.group(1) or "", value).strip()
            main, _, details = sec.partition("<details")
            zh = re.search(r"```text\n(.*?)\n```", main, re.S)
            en = re.search(r"```text\n(.*?)\n```", details, re.S)
            audience = [a for a, word in (("teacher", "老师"), ("teacher", "班主任"), ("student", "学生"))
                        if word in re.sub(r"（[^）]*）", "", fields["who"])]
            out.append({"id": pid, "title": title, "category": category, **fields,
                        "audience": sorted(set(audience)) or ["teacher"],
                        "zh": zh.group(1) if zh else "", "en": en.group(1) if en else "",
                        "url": f"{path.stem}.html#{anchor(head)}"})
    ids = [p["id"] for p in out]
    if len(ids) != len(set(ids)):
        raise SystemExit("提示词编号重复")
    return out


def collect() -> dict[str, str]:
    """返回 {仓库内路径: 网站内路径}。"""
    m: dict[str, str] = {}
    for src, dst in {**RENAME, **WEB_TEMPLATES}.items():
        if (ROOT / src).exists():
            m[src] = dst
    for f in INCLUDE_FILES:
        if (ROOT / f).exists():
            m[f] = f
    for d in INCLUDE_DIRS:
        base = ROOT / d
        if not base.exists():
            continue
        for p in sorted(base.rglob("*.md")):
            rel = p.relative_to(ROOT).as_posix()
            m[rel] = rel
    for f in STATIC:
        if (ROOT / f).exists():
            m[f] = f
    return m


def rewrite_links(text: str, src_rel: str, dst_rel: str, mapping: dict[str, str], site_pages: set) -> str:
    src_dir = posixpath.dirname(src_rel)
    dst_dir = posixpath.dirname(dst_rel)

    def fix(mo: re.Match) -> str:
        target = mo.group(2)
        if target.startswith(SITE_URL):
            path, _, frag = target[len(SITE_URL):].partition("#")
            md = "index.md" if path in ("", "index.html") else (path[:-5] + ".md" if path.endswith(".html") else path)
            if md in site_pages:
                new = posixpath.relpath(md, dst_dir or ".")
                return mo.group(1) + new + (("#" + frag) if frag else "") + mo.group(3)
            return mo.group(0)
        if target.startswith(("http://", "https://", "mailto:", "#", "data:")):
            return mo.group(0)
        path, _, frag = target.partition("#")
        if not path:
            return mo.group(0)
        repo_target = posixpath.normpath(posixpath.join(src_dir, path))
        if repo_target in mapping:
            new = posixpath.relpath(mapping[repo_target], dst_dir or ".")
        elif (ROOT / repo_target).is_dir():
            readme = posixpath.join(repo_target, "README.md")
            if readme in mapping:
                new = posixpath.relpath(mapping[readme], dst_dir or ".")
            else:
                new = f"{REPO_URL}/tree/main/{repo_target}"
        else:
            new = f"{REPO_URL}/blob/main/{repo_target}"
        return mo.group(1) + new + (("#" + frag) if frag else "") + mo.group(3)

    out, in_code = [], False
    for line in text.splitlines(keepends=True):
        if FENCE_RE.match(line):
            in_code = not in_code
            out.append(line)
            continue
        out.append(line if in_code else LINK_RE.sub(fix, line))
    return "".join(out)


def case_summary_table(fm: dict, score: int) -> str:
    pr = fm.get("practicality") or {}
    ed = fm.get("evidence_detail") or {}
    rows = [
        ("学段 Stage", f"{fm.get('stage')} / {S.en(fm.get('stage'))}"),
        ("国家/地区 Country", f"{fm.get('country_region')} / {S.country_en(fm.get('country_region'))}"),
        ("学科 Subject", f"{fm.get('subject_area')} / {S.en(fm.get('subject_area'))}"),
        ("AI 角色 AI role", f"{fm.get('ai_role')} / {S.en(fm.get('ai_role'))}"),
        ("证据 Evidence", f"{fm.get('evidence_level')} / {S.en(fm.get('evidence_level'))}"),
        ("证据强度 Evidence score", f"{'●' * score}{'○' * (5 - score)} {score}/5"),
        ("撤掉 AI 测过 Tested without AI", f"{ed.get('tested_without_ai')} / {S.en(ed.get('tested_without_ai'))}"),
        ("实施者 Implementer", f"{ed.get('implementer')} / {S.en(ed.get('implementer'))}"),
        ("模型时代 Model era", f"{fm.get('model_era')}"),
        ("成本 Cost", f"{pr.get('cost_access')} / {S.en(pr.get('cost_access'))}"),
        ("核查日期 Verified", f"{fm.get('verified_date')}"),
    ]
    lines = ["", "| 案例速览 At a glance | |", "|---|---|"]
    lines += [f"| {k} | {str(v).replace('|', '/')} |" for k, v in rows]
    return "\n".join(lines) + "\n"


def insert_after_h1(body: str, block: str) -> str:
    m = re.search(r"^# .+$", body, re.M)
    if not m:
        return block + body
    return body[:m.end()] + "\n" + block + body[m.end():]


def nav_title(c: dict) -> str:
    return f"{c['id']} {c.get('country_region')} · {c.get('subject')}"[:60]


BROWSE_ZH = """---
title: 案例浏览
hide:
  - toc
---

# 案例浏览

按条件筛选全部案例。证据强度是编者按 [SCHEMA.md §5](SCHEMA.md) 计算的启发式评分（0–5），不是官方评级。[English](en/browse.md)

<div id="atc-browser" data-lang="zh" data-json="data/cases.json" data-root=""></div>
"""

BROWSE_EN = """---
title: Browse cases
hide:
  - toc
---

# Browse cases

Filter all cases. The evidence score (0–5) is the curators' heuristic (see [SCHEMA.md §5](../SCHEMA.md)), not an official rating. Case write-ups are in Chinese; each opens with an English Teacher Quick Card. [中文](../browse.md)

<div id="atc-browser" data-lang="en" data-json="../data/cases.json" data-root="../"></div>
"""


# ---------------------------------------------------------------- 生成页面用的小工具

def html_link(md_path: str) -> str:
    return md_path[:-3] + ".html"


def rel(target: str, from_page: str) -> str:
    return posixpath.relpath(target, posixpath.dirname(from_page) or ".")


def first_h1(text: str) -> str:
    m = re.search(r"^# (.+)$", text, re.M)
    return m.group(1).strip() if m else ""


def short_title(h1: str) -> str:
    for sep in ("：", "（", " ("):
        if sep in h1:
            h1 = h1.split(sep, 1)[0]
    return h1.strip()


def case_ids_in(text: str) -> set[str]:
    """找出文本中提到的案例编号，包括“ATC-007、012、018”这样的简写。"""
    ids = set()
    for mo in ID_LIST_RE.finditer(text):
        ids.add("ATC-" + mo.group(1))
        ids.update("ATC-" + x for x in re.findall(r"\d{3}", mo.group(2) or ""))
    return ids


def dots(score: int) -> str:
    return f"{'●' * score}{'○' * (5 - score)} {score}/5"


def oneline(s: str, n: int = 0) -> str:
    s = re.sub(r"\s+", " ", s or "").strip()
    return (s[: n - 1] + "…") if n and len(s) > n else s


def lead(s: str, n: int) -> str:
    """取开头的完整分句，避免把数字从中间截断。"""
    out = ""
    for part in re.split(r"(?<=[。；])", oneline(s)):
        if out and len(out) + len(part) > n:
            break
        out += part
    return out[:-1] + "。" if out.endswith("；") else out


# 各页面属于进阶路线（guides/roadmap.md）的哪一阶段；页尾据此给出“下一步”
ROADMAP = "guides/roadmap.md"
STAGE_PAGES = {
    1: ["toolkit/prompt-library/01-", "toolkit/prompt-library/02-", "toolkit/prompt-library/05-",
        "toolkit/prompt-library/06-", "toolkit/prompts/phase-by-phase"],
    2: ["toolkit/prompt-library/03-", "toolkit/prompt-library/04-", "toolkit/prompt-library/08-",
        "toolkit/prompt-library/09-", "toolkit/student-guidance/", "toolkit/lessons/", "toolkit/assessment/",
        "toolkit/policies/"],
    3: ["toolkit/prompts/guardrailed", "toolkit/prompts/simulation", "toolkit/checklists/launching", "model-eval/"],
    4: ["toolkit/process/", "toolkit/prompt-library/07-", "toolkit/rubrics/"],
    5: ["toolkit/pd/", "toolkit/checklists/choosing", "toolkit/communication/"],
}


def next_step(src: str, dst: str) -> str:
    stage = next((n for n, prefixes in STAGE_PAGES.items() if any(src.startswith(x) for x in prefixes)), None)
    if stage is None:
        return ""
    heads = re.findall(r"(?m)^## (阶段 \d：.+)$", (ROOT / ROADMAP).read_text(encoding="utf-8"))
    link = lambda n: f"[{heads[n - 1]}]({rel(ROADMAP, dst)}#{anchor(heads[n - 1])})"
    text = f"这一页属于进阶路线的 {link(stage)}。"
    if stage < len(heads):
        text += f"做到之后，下一步是 {link(stage + 1)}。"
    return f'\n<div class="atc-next" markdown>\n\n**下一步**：{text}\n\n</div>\n'


def topic_pages(cases: list[dict]) -> list[dict]:
    """专题：按学科、学段、AI 用途。返回 [{kind, value, path, title, title_en, cases}]。"""
    out = []
    kinds = [("subject", "subject_area", S.SUBJECT_AREAS, SUBJECT_SLUG, "学科"),
             ("stage", "stage", [s for s, _ in S.STAGES], STAGE_SLUG, "学段"),
             ("role", "ai_role", S.AI_ROLES, ROLE_SLUG, "AI 用途")]
    for kind, field, values, slugs, label in kinds:
        for v in values:
            cs = sorted((c for c in cases if c.get(field) == v), key=lambda c: (-c["_evidence_score"], c["id"]))
            if cs:
                out.append({"kind": kind, "label": label, "value": v, "path": f"topics/{kind}-{slugs[v]}.md",
                            "title": v, "title_en": S.en(v), "cases": cs, "slug": slugs[v]})
    return out


def toolkit_items(mapping: dict[str, str]) -> list[dict]:
    items = []
    for src, dst in sorted(mapping.items()):
        if src.startswith("toolkit/") and src.endswith(".md") and not src.endswith(("README.md", "browse.md")):
            text = (ROOT / src).read_text(encoding="utf-8")
            h1 = first_h1(text) or Path(src).stem
            items.append({"path": dst, "title": h1, "short": short_title(h1), "ids": case_ids_in(text)})
    return items


def related_patterns(ids: set[str], pats: list[dict]) -> list[tuple[dict, int]]:
    res = []
    for p in pats:
        n = len(ids & set(p.get("cases") or [])) + len(ids & set(p.get("counter_cases") or []))
        if n:
            res.append((p, n))
    return sorted(res, key=lambda x: (-x[1], x[0]["id"]))


def related_tools(ids: set[str], tools: list[dict], limit: int = 6) -> list[dict]:
    scored = [(len(ids & t["ids"]), t) for t in tools]
    return [t for n, t in sorted(scored, key=lambda x: (-x[0], x[1]["path"])) if n][:limit]


def case_footer(c: dict, dst: str, pats: list[dict], tools: list[dict], topics: list[dict],
                translations: dict[str, list[tuple[str, str]]]) -> str:
    cid = c["id"]
    lines = ["", '<div class="atc-related" markdown>', "", "## 相关内容 Related", ""]
    sup = [p for p in pats if cid in (p.get("cases") or [])]
    cnt = [p for p in pats if cid in (p.get("counter_cases") or [])]
    if sup or cnt:
        bits = [f"[{p['id']} {p['title']}]({rel(p['_path'], dst)})" for p in sup]
        bits += [f"[{p['id']} {p['title']}]({rel(p['_path'], dst)})（反例或边界）" for p in cnt]
        lines.append("- **教学模式 Patterns**：" + " · ".join(bits))
    tl = [t for t in tools if cid in t["ids"]]
    if tl:
        lines.append("- **工具包 Toolkit**：" + " · ".join(f"[{t['short']}]({rel(t['path'], dst)})" for t in tl))
    if translations.get(cid):
        lines.append("- **其他语言 Other languages**：" + " · ".join(
            f"[{LANG_NAMES.get(lang, lang)}]({rel(path, dst)})" for lang, path in translations[cid]))
    tp = [tp for tp in topics if c in tp["cases"]]
    if tp:
        lines.append("- **同专题 Topics**：" + " · ".join(f"[{x['title']}]({rel(x['path'], dst)})" for x in tp))
    url = SITE_URL + html_link(c["_path"])
    lines += ["", "**引用本案例卡 Cite this card**", "",
              f"> 全球 AI 辅助教学案例库（AI Teaching Cases）. {cid}：{c.get('title')}. 核查日期 {c.get('verified_date')}. {url}",
              "",
              "研究结论请同时引用原始文献（见上方“原始出处与核查记录”）。Please also cite the original study.",
              "",
              f"[发现错误？提交纠错 Report a correction]({REPO_URL}/issues/new?template=correction.yml&title="
              + quote(f"[纠错] {cid} ") + ")",
              "", "</div>", ""]
    return "\n".join(lines)


def render_topic(tp: dict, topics: list[dict], pats: list[dict], tools: list[dict]) -> str:
    dst = tp["path"]
    ids = {c["id"] for c in tp["cases"]}
    out = ["---", f"title: {json.dumps(tp['title'] + ' · ' + tp['title_en'], ensure_ascii=False)}",
           "description: " + json.dumps(f"{tp['label']}专题：{tp['title']}，共 {len(ids)} 个案例。", ensure_ascii=False),
           "---", "", f"# {tp['title']} · {tp['title_en']}", "",
           f"{tp['label']}专题，共 **{len(ids)}** 个案例，按证据强度排序。"
           f"证据强度和“撤掉 AI 测过”怎么看，见 [怎么读懂证据]({rel('guides/reading-evidence.md', dst)})。", ""]
    for c in tp["cases"]:
        q = S.quick_card(c["_body"], "zh")
        ed, pr = c.get("evidence_detail") or {}, c.get("practicality") or {}
        out += [f"### [{nav_title(c)}]({rel(c['_path'], dst)})", "",
                f"{c.get('stage')} · {c.get('ai_role')} · 证据强度 {dots(c['_evidence_score'])} · "
                f"撤掉 AI 测过：{ed.get('tested_without_ai')} · 成本：{pr.get('cost_access')} · 教师准备：{pr.get('teacher_prep')}", "",
                f"**效果如何**：{oneline(q.get('效果如何'))}", "",
                f"**最大的坑**：{oneline(q.get('最大的坑'))}", ""]
    rp = related_patterns(ids, pats)
    if rp:
        out += ["## 相关教学模式", ""] + [f"- [{p['id']} {p['title']}]({rel(p['_path'], dst)})：{oneline(p.get('summary'), 90)}"
                                     for p, _ in rp] + [""]
    rt = related_tools(ids, tools)
    if rt:
        out += ["## 相关工具", ""] + [f"- [{t['title']}]({rel(t['path'], dst)})" for t in rt] + [""]
    out += ["## 其他专题", ""]
    for kind_label in ("学科", "学段", "AI 用途"):
        same = [x for x in topics if x["label"] == kind_label and x is not tp]
        out.append(f"- **{kind_label}**：" + " · ".join(f"[{x['title']}]({rel(x['path'], dst)}) ({len(x['cases'])})" for x in same))
    out += ["", f"[全部专题]({rel('topics/index.md', dst)}) · [案例浏览]({rel('browse.md', dst)})", ""]
    return "\n".join(out)


def render_topic_index(topics: list[dict]) -> str:
    dst = "topics/index.md"
    out = ["---", "title: 专题", "---", "", "# 专题 Topics", "",
           "按学科、学段和 AI 用途把案例归到一起。每个专题页都列出案例的效果和最大的坑，以及相关的教学模式和工具。"
           f"想组合筛选，请用 [案例浏览]({rel('browse.md', dst)})。English: [Topics]({rel('en/topics.md', dst)})", ""]
    for kind_label in ("学科", "学段", "AI 用途"):
        out += [f"## 按{kind_label}", "", "| 专题 | English | 案例数 |", "|---|---|---|"]
        out += [f"| [{x['title']}]({rel(x['path'], dst)}) | {x['title_en']} | {len(x['cases'])} |"
                for x in topics if x["label"] == kind_label]
        out.append("")
    return "\n".join(out)


def render_topics_en(topics: list[dict]) -> str:
    dst = "en/topics.md"
    out = ["---", "title: Topics", "---", "", "# Topics", "",
           f"Cases grouped by subject, sorted by evidence score. Each case opens with an English quick card. "
           f"Combine filters in the [case browser]({rel('en/browse.md', dst)}). [中文专题]({rel('topics/index.md', dst)})", ""]
    for x in (t for t in topics if t["kind"] == "subject"):
        out += [f"## {x['title_en']} {{#{x['slug']}}}", ""]
        for c in x["cases"]:
            q = S.quick_card(c["_body"], "en")
            ed = c.get("evidence_detail") or {}
            out += [f"- **[{c['id']}]({rel(c['_path'], dst)})** {c.get('title_en')}  ",
                    f"  {S.en(c.get('stage'))} · {S.country_en(c.get('country_region'))} · Evidence {dots(c['_evidence_score'])} · "
                    f"Tested without AI: {S.en(ed.get('tested_without_ai'))}  ",
                    f"  *What happened:* {oneline(q.get('What happened'))}"]
        out.append("")
    out += ["## By AI role {#by-role}", "", "| AI role | Cases |", "|---|---|"]
    for x in (t for t in topics if t["kind"] == "role"):
        out.append(f"| {x['title_en']} | " + ", ".join(f"[{c['id']}]({rel(c['_path'], dst)})" for c in x["cases"]) + " |")
    out += ["", "## By stage {#by-stage}", "", "| Stage | Cases |", "|---|---|"]
    for x in (t for t in topics if t["kind"] == "stage"):
        out.append(f"| {x['title_en']} | " + ", ".join(f"[{c['id']}]({rel(c['_path'], dst)})" for c in x["cases"]) + " |")
    out.append("")
    return "\n".join(out)


def render_pitfalls(cases: list[dict], lang: str) -> str:
    zh = lang == "zh"
    dst = "pitfalls.md" if zh else "en/pitfalls.md"
    key = "最大的坑" if zh else "Biggest pitfall"
    P = lambda pid, suffix: next((p["_path"].replace(".md", suffix) for p in S.load_patterns() if p["id"] == pid), "")
    sfx = ".md" if zh else ".en.md"
    if zh:
        out = ["---", "title: 避坑清单", "description: 全部案例“最大的坑”汇总：别人在哪里翻过车。", "---", "",
               "# 避坑清单", "",
               "每个案例速读卡里的“最大的坑”，按 AI 用途汇总在这里。反复出现的三类坑，分别对应三个模式："
               f"[只给工具不教用法]({rel(P('P01', sfx), dst)})、[AI 直接给答案]({rel(P('P02', sfx), dst)})、"
               f"[用 AI 时的成绩被当成学会了]({rel(P('P05', sfx), dst)})。"
               f"上线前可以对照 [检查清单]({rel('toolkit/checklists/launching-an-ai-tool.md', dst)}) 过一遍。[English]({rel('en/pitfalls.md', dst)})", ""]
    else:
        out = ["---", "title: Pitfall digest", "---", "", "# Pitfall digest", "",
               "The \"Biggest pitfall\" line from every case, grouped by AI role. Three pitfalls keep recurring: "
               f"[access without teaching usage]({rel(P('P01', sfx), dst)}), [AI handing out answers]({rel(P('P02', sfx), dst)}), "
               f"and [treating scores achieved with AI as learning]({rel(P('P05', sfx), dst)}). "
               f"Before launch, run through the [checklist]({rel('toolkit/checklists/launching-an-ai-tool.md', dst)}). [中文]({rel('pitfalls.md', dst)})", ""]
    for role in S.AI_ROLES:
        cs = sorted((c for c in cases if c.get("ai_role") == role), key=lambda c: c["id"])
        if not cs:
            continue
        out += [f"## {role if zh else S.en(role)}", ""]
        for c in cs:
            q = S.quick_card(c["_body"], lang)
            name = nav_title(c) if zh else f"{c['id']} {S.country_en(c.get('country_region'))}"
            out.append(f"- **[{name}]({rel(c['_path'], dst)})**：{oneline(q.get(key))}" if zh else
                       f"- **[{name}]({rel(c['_path'], dst)})**: {oneline(q.get(key))}")
        out.append("")
    return "\n".join(out)


TAGS_PAGE = """---
title: 标签 Tags
---

# 标签 Tags

案例卡上的关键词。点击案例页标题下方的标签也会来到这里。Keywords used on case cards (in Chinese).

<!-- material/tags -->
"""


def fill_home(text: str, lang: str, cases: list[dict], topics: list[dict], n_patterns: int, n_tools: int) -> str:
    zh = lang == "zh"
    dst = "index.md" if zh else "en/index.md"
    countries = {c["country_region"] for c in cases if not str(c["country_region"]).startswith("跨国")}
    as_of = S.data_as_of(cases)
    if zh:
        stats = (f'<p class="atc-stats">{len(cases)} 个案例 · {len(countries)} 个国家/地区 · {n_patterns} 个教学模式 · '
                 f"{n_tools} 份工具 · 数据更新至 {as_of}</p>")
    else:
        stats = (f'<p class="atc-stats">{len(cases)} cases · {len(countries)} countries · {n_patterns} patterns · '
                 f"{n_tools} toolkit items · updated {as_of}</p>")
    subj = [t for t in topics if t["kind"] == "subject"]
    if zh:
        subjects = " · ".join(f"[{t['title']}]({rel(t['path'], dst)}) ({len(t['cases'])})" for t in subj)
    else:
        subjects = " · ".join(f"[{t['title_en']}]({rel('en/topics.md', dst)}#{t['slug']}) ({len(t['cases'])})" for t in subj)
    latest = sorted(cases, key=lambda c: (str(c.get("verified_date")), c["id"]), reverse=True)[:4]
    rows = []
    for c in latest:
        q = S.quick_card(c["_body"], lang)
        if zh:
            rows.append(f"- **[{nav_title(c)}]({rel(c['_path'], dst)})**：{lead(q.get('效果如何'), 70)}")
        else:
            rows.append(f"- **[{c['id']}]({rel(c['_path'], dst)})** {c.get('title_en')}")
    text = text.replace("<!-- site:stats -->", stats).replace("<!-- site:subjects -->", subjects)
    return text.replace("<!-- site:latest -->", "\n".join(rows))


def main() -> int:
    if OUT.exists():
        shutil.rmtree(OUT)
    mapping = collect()
    all_cases = S.load_cases()
    cases = {c["_path"]: c for c in all_cases}
    pats = S.load_patterns()
    topics = topic_pages(all_cases)
    tools = toolkit_items(mapping)
    translations: dict[str, list[tuple[str, str]]] = {}
    for v in sorted(mapping.values()):
        parts = v.split("/")
        if v.startswith("translations/") and len(parts) == 3 and parts[2].startswith("ATC-"):
            translations.setdefault(Path(parts[2]).stem, []).append((parts[1], v))
    generated = {"browse.md": BROWSE_ZH, "en/browse.md": BROWSE_EN, "tags.md": TAGS_PAGE,
                 "topics/index.md": render_topic_index(topics), "en/topics.md": render_topics_en(topics),
                 "pitfalls.md": render_pitfalls(all_cases, "zh"), "en/pitfalls.md": render_pitfalls(all_cases, "en")}
    for tp in topics:
        generated[tp["path"]] = render_topic(tp, topics, pats, tools)
    site_pages = set(mapping.values()) | set(generated)

    for src, dst in mapping.items():
        out = OUT / dst
        out.parent.mkdir(parents=True, exist_ok=True)
        if not src.endswith(".md"):
            shutil.copy2(ROOT / src, out)
            continue
        text = (ROOT / src).read_text(encoding="utf-8")
        if src in WEB_TEMPLATES:
            text = fill_home(text, "en" if src.endswith(".en.md") else "zh", all_cases, topics, len(pats), len(tools))
        else:
            text = rewrite_links(text, src, dst, mapping, site_pages)
        if src in cases:
            c = cases[src]
            fm_text, body = text.split("\n---\n", 1) if text.startswith("---\n") else ("", text)
            body = insert_after_h1(body, case_summary_table(c, c["_evidence_score"]))
            body = body.rstrip() + "\n" + case_footer(c, dst, pats, tools, topics, translations)
            desc = oneline(S.quick_card(c["_body"], "zh").get("效果如何"), 160)
            if fm_text and desc:
                fm_text += "\ndescription: " + json.dumps(desc, ensure_ascii=False)
            text = (fm_text + "\n---\n" + body) if fm_text else body
        footer = next_step(src, dst)
        if footer:
            text = text.rstrip() + "\n" + footer
        out.write_text(text, encoding="utf-8")

    for dst, text in generated.items():
        (OUT / dst).parent.mkdir(parents=True, exist_ok=True)
        (OUT / dst).write_text(text, encoding="utf-8")
    prompts = load_prompts()
    (OUT / "data").mkdir(parents=True, exist_ok=True)
    (OUT / "data/prompts.json").write_text(json.dumps({"prompts": prompts}, ensure_ascii=False), encoding="utf-8")

    assets = ROOT / "site-assets"
    if assets.exists():
        shutil.copytree(assets, OUT / "assets", dirs_exist_ok=True)

    # ------------------------------------------------------------ 导航
    def exists(p):
        return (OUT / p).exists()

    def page(title, p):
        return {title: p} if exists(p) else None

    def section(title, items):
        items = [i for i in items if i]
        return {title: items} if items else None

    by_stage: dict[str, list] = {}
    for c in sorted(all_cases, key=lambda c: c["id"]):
        by_stage.setdefault(c["stage"], []).append({nav_title(c): c["_path"]})

    pattern_items = [page("模式总览", "patterns/README.md")]
    pattern_items += [{f"{p['id']} {p['title']}": p["_path"]} for p in pats]
    pattern_items += [page("开放问题", "patterns/open-questions.md"), page("避坑清单", "pitfalls.md")]
    pattern_en = [{f"{p['id']} {p['title_en']}": p["_path"].replace(".md", ".en.md")} for p in pats
                  if exists(p["_path"].replace(".md", ".en.md"))]
    pattern_en += [page("Open questions", "patterns/open-questions.en.md")]

    tool_groups: dict[str, list] = {g: [] for g, _ in TOOLKIT_GROUPS}
    tool_groups["其他"] = []
    for t in tools:
        g = next((g for g, prefixes in TOOLKIT_GROUPS if any(t["path"].startswith(x) for x in prefixes)), "其他")
        tool_groups[g].append({t["short"]: t["path"]})
    tool_groups["提示词库"] = [t for t in tool_groups["提示词库"]
                          if not any(k in p for k in ("browse.md", "workflows.md") for p in t.values())]
    tool_groups["提示词库"][:0] = [page("提示词库总览", "toolkit/prompt-library/README.md"),
                              page("提示词速查（搜索与填空）", "toolkit/prompt-library/browse.md"),
                              page("组合用法", "toolkit/prompt-library/workflows.md")]
    toolkit = [page("工具包总览", "toolkit/README.md")] + [section(g, items) for g, items in tool_groups.items()]

    def topic_nav(label):
        return section(f"按{label}", [{x["title"]: x["path"]} for x in topics if x["label"] == label])

    translations_nav = [{posixpath.dirname(p).split("/")[-1] + " · " + Path(p).stem: p}
                        for p in sorted(v for v in mapping.values() if v.startswith("translations/") and v.count("/") == 2)]
    newsletters = [{Path(p).stem: p} for p in sorted(v for v in mapping.values() if v.startswith("newsletter/") and not v.endswith("README.md"))]
    reports = [{Path(p).stem: p} for p in sorted(v for v in mapping.values() if v.startswith("reports/") and not v.endswith("README.md"))]

    nav = [x for x in [
        page("首页", "index.md"),
        section("从这里开始", [page("按身份找", "guides/start-here.md"), page("进阶路线与自测", "guides/roadmap.md")]),
        section("找案例", [page("案例浏览", "browse.md"), page("专题总览", "topics/index.md"),
                        topic_nav("学科"), topic_nav("学段"), topic_nav("AI 用途"),
                        page("标签", "tags.md"), page("案例索引", "cases-index.md"),
                        section("全部案例", [section(stage, items) for stage, items in by_stage.items()])]),
        section("教学模式", pattern_items),
        section("工具包", toolkit),
        section("模型评测", [page("怎么判断模型适不适合教学", "model-eval/README.md"),
                         page("老师自己的模型评测", "model-eval/teacher-eval-protocol.md"),
                         page("学科测试题", "model-eval/test-bank.md"),
                         page("在线评分表", "model-eval/scoresheet.md")]),
        section("读懂证据", [page("怎么读懂证据", "guides/reading-evidence.md"), page("术语表", "guides/glossary.md"),
                         page("常见问题", "guides/faq.md")]),
        section("参与", [page("参与贡献", "CONTRIBUTING.md"),
                       section("实践笔记", [page("说明", "practice-notes/README.md"), page("模板", "practice-notes/template.md")]),
                       section("研究速递", [page("说明", "research-digest/README.md"), page("模板", "research-digest/template.md")]),
                       section("多语言 Translations", [page("说明", "translations/README.md")] + translations_nav),
                       page("在线投稿", "docs/submission-form.md"), page("联系作者", "docs/author-outreach.md")]),
        section("通讯与报告", [page("通讯说明", "newsletter/README.md")] + newsletters
                + [page("证据报告说明", "reports/README.md")] + reports + [page("更新记录", "CHANGELOG.md")]),
        section("English", [page("Home", "en/index.md"), page("Start here", "guides/start-here.en.md"),
                            page("Browse cases", "en/browse.md"), page("Topics", "en/topics.md"),
                            page("Pitfall digest", "en/pitfalls.md"), page("Case index", "en/cases-index.md"),
                            section("Patterns", pattern_en), page("How to read the evidence", "guides/reading-evidence.en.md"),
                            page("About this project", "en/overview.md")]),
        section("关于", [page("关于我们", "docs/about.md"), page("项目概览", "overview.md"), page("案例卡规范", "SCHEMA.md"),
                       page("审核与更正", "docs/review-process.md"), page("UNESCO 能力框架对应", "docs/frameworks/unesco-ai-cft.md"),
                       page("开放数据", "data/README.md"), page("网站设计", "docs/site-design.md"),
                       page("网站构建", "docs/site.md"), page("发布流程", "docs/publishing.md")]),
    ] if x]

    GEN_CFG.write_text("# 由 scripts/build_site.py 生成，请勿手工修改。\nINHERIT: mkdocs.yml\n"
                       + "nav: " + json.dumps(nav, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    n_md = sum(1 for v in mapping.values() if v.endswith(".md")) + len(generated)
    print(f"已生成 _site_src/（{n_md} 个页面，含 {len(topics)} 个专题页）与 mkdocs.gen.yml；"
          "下一步：mkdocs build -f mkdocs.gen.yml --strict")
    return 0


if __name__ == "__main__":
    sys.exit(main())
