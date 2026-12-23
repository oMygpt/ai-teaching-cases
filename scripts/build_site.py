#!/usr/bin/env python3
"""把仓库内容整理成 MkDocs 网站源文件（_site_src/）并生成带导航的配置 mkdocs.gen.yml。

做的事：
  - 复制 README、索引、案例卡、模式页、工具包、实践笔记、研究速递、多语言版本和部分 docs/ 到 _site_src/；
  - README.md → index.md（中文首页），README.en.md → en/index.md，INDEX.md → cases-index.md，INDEX.en.md → en/cases-index.md；
  - 重写相对链接：目标也在网站里就改成网站内的相对路径；不在网站里（脚本、表单 .yml 等）就改成 GitHub 链接；
  - 在每张案例卡标题下插入一张“案例速览”表（学段、国家、证据、证据强度、模型时代、成本）；
  - 生成案例浏览页 browse.md / en/browse.md（读取 data/cases.json 的筛选器）；
  - 写出 mkdocs.gen.yml（INHERIT: mkdocs.yml，再加上按学段分组的导航）。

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
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import atc_schema as S  # noqa: E402

ROOT = S.ROOT
OUT = ROOT / "_site_src"
GEN_CFG = ROOT / "mkdocs.gen.yml"
REPO_URL = "https://github.com/oMygpt/ai-teaching-cases"

# 进入网站的目录与单个文件（相对仓库根目录）
INCLUDE_DIRS = ["cases", "patterns", "toolkit", "practice-notes", "research-digest", "translations",
                "docs/frameworks", "newsletter", "reports"]
INCLUDE_FILES = ["SCHEMA.md", "CONTRIBUTING.md", "docs/review-process.md", "docs/author-outreach.md",
                 "docs/submission-form.md", "docs/site.md", "data/README.md"]
RENAME = {"README.md": "index.md", "README.en.md": "en/index.md",
          "INDEX.md": "cases-index.md", "INDEX.en.md": "en/cases-index.md"}
STATIC = ["data/cases.json", "data/patterns.json", "LICENSE", "LICENSE-CODE", "CITATION.cff"]

LINK_RE = re.compile(r"(!?\[[^\]]*\]\()([^)\s]+)((?:\s+\"[^\"]*\")?\))")
FENCE_RE = re.compile(r"^\s*```")


def collect() -> dict[str, str]:
    """返回 {仓库内路径: 网站内路径}。"""
    m: dict[str, str] = {}
    for src, dst in RENAME.items():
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


def rewrite_links(text: str, src_rel: str, dst_rel: str, mapping: dict[str, str]) -> str:
    src_dir = posixpath.dirname(src_rel)
    dst_dir = posixpath.dirname(dst_rel)

    def fix(mo: re.Match) -> str:
        target = mo.group(2)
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


def main() -> int:
    if OUT.exists():
        shutil.rmtree(OUT)
    mapping = collect()
    cases = {c["_path"]: c for c in S.load_cases()}

    for src, dst in mapping.items():
        out = OUT / dst
        out.parent.mkdir(parents=True, exist_ok=True)
        if not src.endswith(".md"):
            shutil.copy2(ROOT / src, out)
            continue
        text = (ROOT / src).read_text(encoding="utf-8")
        text = rewrite_links(text, src, dst, mapping)
        if src in cases:
            c = cases[src]
            fm_text, body = text.split("\n---\n", 1) if text.startswith("---\n") else ("", text)
            body = insert_after_h1(body, case_summary_table(c, c["_evidence_score"]))
            text = (fm_text + "\n---\n" + body) if fm_text else body
        out.write_text(text, encoding="utf-8")

    (OUT / "browse.md").write_text(BROWSE_ZH, encoding="utf-8")
    (OUT / "en").mkdir(exist_ok=True)
    (OUT / "en" / "browse.md").write_text(BROWSE_EN, encoding="utf-8")
    assets = ROOT / "site-assets"
    if assets.exists():
        shutil.copytree(assets, OUT / "assets", dirs_exist_ok=True)

    # 导航
    by_stage: dict[str, list] = {}
    for c in sorted(cases.values(), key=lambda c: c["id"]):
        by_stage.setdefault(c["stage"], []).append({nav_title(c): c["_path"]})
    pats = S.load_patterns()

    def exists(p):
        return (OUT / p).exists()

    def page(title, p):
        return {title: p} if exists(p) else None

    def section(title, items):
        items = [i for i in items if i]
        return {title: items} if items else None

    pattern_items = [page("模式总览", "patterns/README.md")]
    pattern_items += [{f"{p['id']} {p['title']}": p["_path"]} for p in pats]
    pattern_items += [page("开放问题", "patterns/open-questions.md")]
    pattern_en = [{f"{p['id']} {p['title_en']}": p["_path"].replace(".md", ".en.md")} for p in pats
                  if exists(p["_path"].replace(".md", ".en.md"))]
    pattern_en += [page("Open questions", "patterns/open-questions.en.md")]
    toolkit = [page("工具包总览", "toolkit/README.md")] + [
        {Path(p).stem: p} for p in sorted(v for v in mapping.values() if v.startswith("toolkit/") and not v.endswith("README.md"))]
    translations = [{posixpath.dirname(p).split("/")[-1] + " · " + Path(p).stem: p}
                    for p in sorted(v for v in mapping.values() if v.startswith("translations/") and v.count("/") == 2)]
    newsletters = [{Path(p).stem: p} for p in sorted(v for v in mapping.values() if v.startswith("newsletter/") and not v.endswith("README.md"))]
    reports = [{Path(p).stem: p} for p in sorted(v for v in mapping.values() if v.startswith("reports/") and not v.endswith("README.md"))]

    nav = [x for x in [
        page("首页", "index.md"),
        page("案例浏览", "browse.md"),
        page("案例索引", "cases-index.md"),
        section("案例", [section(stage, items) for stage, items in by_stage.items()]),
        section("教学模式", pattern_items),
        section("工具包", toolkit),
        section("实践笔记", [page("说明", "practice-notes/README.md"), page("模板", "practice-notes/template.md")]),
        section("研究速递", [page("说明", "research-digest/README.md"), page("模板", "research-digest/template.md")]),
        section("通讯与报告", [page("通讯说明", "newsletter/README.md")] + newsletters
                + [page("证据报告说明", "reports/README.md")] + reports),
        section("English", [page("Home", "en/index.md"), page("Browse cases", "en/browse.md"),
                            page("Case index", "en/cases-index.md"), section("Patterns", pattern_en)]),
        section("多语言 Translations", [page("说明", "translations/README.md")] + translations),
        section("关于", [page("案例卡规范", "SCHEMA.md"), page("参与贡献", "CONTRIBUTING.md"),
                       page("审核与更正", "docs/review-process.md"), page("联系作者", "docs/author-outreach.md"),
                       page("在线投稿", "docs/submission-form.md"), page("UNESCO 能力框架对应", "docs/frameworks/unesco-ai-cft.md"),
                       page("开放数据", "data/README.md"), page("网站构建", "docs/site.md")]),
    ] if x]

    GEN_CFG.write_text("# 由 scripts/build_site.py 生成，请勿手工修改。\nINHERIT: mkdocs.yml\n"
                       + "nav: " + json.dumps(nav, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    n_md = sum(1 for v in mapping.values() if v.endswith(".md")) + 2
    print(f"已生成 _site_src/（{n_md} 个页面）与 mkdocs.gen.yml；下一步：mkdocs build -f mkdocs.gen.yml --strict")
    return 0


if __name__ == "__main__":
    sys.exit(main())
