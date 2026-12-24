#!/usr/bin/env python3
"""校验 cases/ 下所有案例卡（v3 规范）以及 patterns/ 下的模式页。

案例卡检查项：
  1. YAML frontmatter 可解析，必填字段齐全且非空（v3 新增 subject_area、model_era、evidence_detail、
     practicality、unesco_cft、followup）
  2. 枚举字段取值合法；evidence_detail / practicality / followup 的子字段齐全且合法；unesco_cft 只能取 15 项能力之一
  3. stage 与所在目录一致；id 格式为 ATC-NNN 且全局唯一；文件名前缀编号与 id 一致
  4. 列表字段类型正确；日期格式；source_urls 为 http(s) 链接且都出现在“原始出处与核查记录”小节
  5. 正文 10 个固定小节齐全、顺序正确、内容非空
  6. 教师速读卡（中、英）五行齐全；“我可以怎么试 / Try it yourself”带【推论】或【出处】标记
  7. “给教师的教学设计要点”至少 4 条，每条都带【出处】或【推论】标记
  8. “关键数字定位”存在，每一条都带定位符（PDF 页、表、图、附录、具名小节），或明确写“待人工核对”
模式页检查项：frontmatter 字段齐全，引用的案例编号都存在，正文包含固定小节。

用法：
  python3 scripts/validate_cases.py            # 只校验
  python3 scripts/validate_cases.py --links    # 额外检查 source_urls 是否可访问（需要联网）
  python3 scripts/validate_cases.py --index    # 校验通过后重新生成 INDEX.md、INDEX.en.md、data/cases.json 和 README 统计
  python3 scripts/validate_cases.py --strict   # 把“待人工核对”也当作错误

退出码：0 = 全部通过；1 = 有错误。只依赖 Python 3 与 PyYAML。
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import atc_schema as S  # noqa: E402

PATTERN_REQUIRED = ["id", "title", "title_en", "summary", "summary_en", "cases", "counter_cases", "evidence_strength", "updated"]
PATTERN_SECTIONS = ["要解决的问题", "核心做法", "证据", "适用边界与反例", "可以直接拿走的做法", "开放问题"]
PATTERN_STRENGTH = {"较强", "中等", "初步"}


def check_links(urls: list[str]) -> list[str]:
    import urllib.error
    import urllib.request
    problems = []
    for u in urls:
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (case-validator)"})
        try:
            with urllib.request.urlopen(req, timeout=25) as resp:
                if resp.status >= 400:
                    problems.append(f"链接返回 {resp.status}: {u}")
        except urllib.error.HTTPError as e:
            if e.code in (404, 410):
                problems.append(f"链接失效 ({e.code}): {u}")
            else:
                print(f"  [提示] {u} 返回 {e.code}，可能是站点拦截自动访问，请人工确认")
        except Exception as e:  # 网络错误
            print(f"  [提示] {u} 无法访问（{type(e).__name__}），请人工确认")
    return problems


def is_date(v) -> bool:
    if isinstance(v, (dt.date, dt.datetime)):
        return True
    return bool(re.match(r"^\d{4}-\d{2}-\d{2}$", str(v)))


def check_frontmatter(fm: dict, path: Path, seen_ids: dict) -> list[str]:
    errs = []
    for k in S.REQUIRED:
        val = fm.get(k)
        if val is None or (isinstance(val, str) and not val.strip()) or (isinstance(val, (list, dict)) and not val):
            errs.append(f"缺少必填字段或为空: {k}")
    for k in S.LIST_FIELDS:
        if k in fm and fm[k] is not None and not isinstance(fm[k], list):
            errs.append(f"字段 {k} 应为列表")
    for k, allowed in S.ENUMS.items():
        if k in fm and fm[k] is not None and str(fm[k]) not in allowed:
            errs.append(f"字段 {k} 取值非法: {fm[k]!r}（允许: {' / '.join(sorted(allowed))}）")

    ed = fm.get("evidence_detail")
    if isinstance(ed, dict):
        for k in ("sample_n", "sample_unit", "duration", "implementer", "outcome_types", "tested_without_ai", "independent_evaluation"):
            if k not in ed:
                errs.append(f"evidence_detail 缺少 {k}")
        if ed.get("sample_n") is not None and not isinstance(ed.get("sample_n"), int):
            errs.append("evidence_detail.sample_n 应为整数或 null（出处未披露）")
        for k, allowed in S.EVIDENCE_DETAIL_ENUMS.items():
            if k in ed and str(ed[k]) not in allowed:
                errs.append(f"evidence_detail.{k} 取值非法: {ed[k]!r}（允许: {' / '.join(allowed)}）")
        ots = ed.get("outcome_types")
        if not isinstance(ots, list) or not ots:
            errs.append("evidence_detail.outcome_types 应为非空列表")
        else:
            for o in ots:
                if o not in S.OUTCOME_TYPES:
                    errs.append(f"evidence_detail.outcome_types 取值非法: {o!r}")
    elif ed is not None:
        errs.append("evidence_detail 应为对象")

    pr = fm.get("practicality")
    if isinstance(pr, dict):
        for k, allowed in S.PRACTICALITY_ENUMS.items():
            if str(pr.get(k)) not in allowed:
                errs.append(f"practicality.{k} 取值非法或缺失: {pr.get(k)!r}（允许: {' / '.join(allowed)}）")
    elif pr is not None:
        errs.append("practicality 应为对象")

    for u in fm.get("unesco_cft") or []:
        if u not in S.UNESCO_CFT:
            errs.append(f"unesco_cft 取值非法: {u!r}（应为 UNESCO 15 项能力之一，如 '4.2 AI–pedagogy integration'）")

    fu = fm.get("followup")
    if isinstance(fu, dict):
        if fu.get("status") not in S.FOLLOWUP_STATUS:
            errs.append(f"followup.status 取值非法: {fu.get('status')!r}（允许: {' / '.join(S.FOLLOWUP_STATUS)}）")
        if fu.get("last_checked") is not None and not is_date(fu["last_checked"]):
            errs.append("followup.last_checked 应为 YYYY-MM-DD 或 null")
        if fu.get("status") != "未回访" and not fu.get("last_checked"):
            errs.append("followup.status 不是“未回访”时必须填写 last_checked")
    elif fu is not None:
        errs.append("followup 应为对象")

    stage_dir = path.parent.name
    if stage_dir not in S.STAGE_DIRS:
        errs.append(f"文件不在 cases/k12、cases/higher-ed 或 cases/lifelong 下: {stage_dir}")
    elif fm.get("stage") and str(fm["stage"]) != S.STAGE_DIRS[stage_dir]:
        errs.append(f"stage={fm['stage']} 与目录 {stage_dir}（{S.STAGE_DIRS[stage_dir]}）不一致")

    cid = str(fm.get("id", ""))
    m = re.match(r"^ATC-(\d{3})$", cid)
    if cid and not m:
        errs.append(f"id 格式应为 ATC-NNN: {cid}")
    if cid:
        if cid in seen_ids:
            errs.append(f"id 重复: {cid}（已见于 {seen_ids[cid]}）")
        else:
            seen_ids[cid] = path.name
    fn = re.match(r"^(\d{3})-", path.name)
    if not fn:
        errs.append("文件名应以三位编号开头，如 001-xxx.md")
    elif m and fn.group(1) != m.group(1):
        errs.append(f"文件名编号 {fn.group(1)} 与 id {cid} 不一致")

    if fm.get("verified_date") is not None and not is_date(fm["verified_date"]):
        errs.append(f"verified_date 应为 YYYY-MM-DD: {fm['verified_date']}")
    for u in fm.get("source_urls") or []:
        if not re.match(r"^https?://", str(u)):
            errs.append(f"source_urls 中不是有效链接: {u}")
    return errs


def check_body(fm: dict, body: str) -> tuple[list[str], list[str]]:
    errs, warns = [], []
    secs = S.parse_sections(body)
    titles = [t for t, _ in secs]
    for s in S.SECTIONS:
        if s not in titles:
            errs.append(f"缺少正文小节: ## {s}")
    if all(s in titles for s in S.SECTIONS) and titles != S.SECTIONS:
        errs.append("正文小节顺序不符合模板或存在多余二级标题: " + " → ".join(titles))
    content = dict(secs)
    for s in S.SECTIONS:
        c = re.sub(r"<!--.*?-->", "", content.get(s, ""), flags=re.S).strip()
        if s in content and (len(c) < 10 or (c.startswith("（") and c.endswith("）") and len(c) < 40)):
            errs.append(f"小节内容为空或仍是模板占位: ## {s}")

    # 速读卡
    for lang, labels, marks in (("zh", S.QUICK_ZH, (S.MARK_INFER, S.MARK_SOURCE)), ("en", S.QUICK_EN, (S.EN_INFER, S.EN_SOURCE))):
        qc = S.quick_card(body, lang)
        missing = [lab for lab in labels if lab not in qc]
        if missing:
            errs.append(f"{'教师速读卡' if lang == 'zh' else 'Teacher Quick Card'} 缺少：{'、'.join(missing)}")
        sec = content.get("教师速读卡" if lang == "zh" else "Teacher Quick Card", "")
        try_line = next((ln for ln in sec.splitlines() if labels[2] in ln), "")
        if try_line and not any(mk in try_line for mk in marks):
            errs.append(f"速读卡“{labels[2]}”一行必须标注 {marks[0]} 或 {marks[1]}")

    # 教学设计要点
    meaning = content.get("意义、价值与可迁移性（意义和价值）", "")
    m = re.search(r"^- \*\*给教师[^\n]*教学设计要点\*\*：\s*\n((?:[ \t]+\S.*\n?)+)", meaning + "\n", re.M)
    if not m:
        errs.append("“意义、价值与可迁移性”小节缺少“- **给教师的教学设计要点**：”列表")
    else:
        items = re.findall(r"^[ \t]+\d+\.\s+(.+)$", m.group(1), re.M)
        if len(items) < 4:
            errs.append(f"“给教师的教学设计要点”应至少 4 条，实际 {len(items)} 条")
        for i, it in enumerate(items, 1):
            if S.MARK_SOURCE not in it and S.MARK_INFER not in it:
                errs.append(f"教学设计要点第 {i} 条缺少【出处】或【推论】标记")

    # 原始出处与关键数字定位
    src = content.get("原始出处与核查记录", "")
    for u in fm.get("source_urls") or []:
        if str(u) not in src:
            errs.append(f"source_urls 中的链接未出现在“原始出处与核查记录”小节: {u}")
    am = re.search(r"^- \*\*关键数字定位\*\*[^\n]*\n((?:[ \t]+- .+\n?)+)", src + "\n", re.M)
    if not am:
        errs.append("“原始出处与核查记录”小节缺少“- **关键数字定位**：”及其子条目")
    else:
        for line in re.findall(r"^[ \t]+- (.+)$", am.group(1), re.M):
            if not S.LOCATOR_RE.search(line):
                errs.append(f"关键数字定位缺少定位符（PDF 第 N 页 / 表 N / 「小节」/ 待人工核对）：{line[:50]}…")
            if "待人工核对" in line:
                warns.append(f"待人工核对：{line[:70]}…")
    return errs, warns


def check_patterns(case_ids: set) -> list[tuple[str, list[str]]]:
    out = []
    for p in sorted(S.PATTERNS_DIR.glob("P*.md")) if S.PATTERNS_DIR.exists() else []:
        errs = []
        fm, body = S.split_frontmatter(p.read_text(encoding="utf-8"))
        if not isinstance(fm, dict):
            out.append((p.relative_to(S.ROOT).as_posix(), ["缺少或无法解析 YAML frontmatter"]))
            continue
        is_en = p.name.endswith(".en.md")
        required = ["id", "title_en", "translation_of"] if is_en else PATTERN_REQUIRED
        for k in required:
            if fm.get(k) in (None, "", []) and not (k == "counter_cases" and fm.get(k) == []):
                errs.append(f"缺少字段: {k}")
        if not is_en:
            if not re.match(r"^P\d{2}$", str(fm.get("id", ""))):
                errs.append(f"id 格式应为 PNN: {fm.get('id')}")
            if fm.get("evidence_strength") not in PATTERN_STRENGTH:
                errs.append(f"evidence_strength 取值非法: {fm.get('evidence_strength')!r}（允许: 较强 / 中等 / 初步）")
            for cid in (fm.get("cases") or []) + (fm.get("counter_cases") or []):
                if cid not in case_ids:
                    errs.append(f"引用了不存在的案例: {cid}")
            titles = [t for t, _ in S.parse_sections(body)]
            for s in PATTERN_SECTIONS:
                if not any(t.startswith(s) for t in titles):
                    errs.append(f"缺少小节: ## {s}")
        out.append((p.relative_to(S.ROOT).as_posix(), errs))
    return out


MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
SKIP_DIRS = {".git", "site", "_site_src", "node_modules", ".venv", "templates", "web"}  # web/ 是网站模板，链接按网站路径写


def check_relative_links() -> list[tuple[str, list[str]]]:
    """检查仓库内所有 Markdown 的相对链接是否指向存在的文件（跳过代码块和外链）。"""
    results = []
    for f in sorted(S.ROOT.rglob("*.md")):
        if any(part in SKIP_DIRS for part in f.relative_to(S.ROOT).parts):
            continue
        errs, in_code = [], False
        for line in f.read_text(encoding="utf-8").splitlines():
            if line.lstrip().startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                continue
            for target in MD_LINK_RE.findall(line):
                if target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                path = target.split("#", 1)[0]
                if not path:
                    continue
                if not (f.parent / path).resolve().exists():
                    errs.append(f"相对链接指向不存在的文件：{target}")
        if errs:
            results.append((str(f.relative_to(S.ROOT)), sorted(set(errs))))
    return results


def main() -> int:
    ap = argparse.ArgumentParser(description="校验 AI 辅助教学案例卡与模式页")
    ap.add_argument("--links", action="store_true", help="联网检查 source_urls")
    ap.add_argument("--index", action="store_true", help="校验通过后重新生成索引、数据集和 README 统计")
    ap.add_argument("--strict", action="store_true", help="把“待人工核对”也视为错误")
    args = ap.parse_args()

    files = sorted(S.CASES_DIR.rglob("*.md"))
    if not files:
        print("没有找到任何案例文件")
        return 1
    seen: dict = {}
    failed, n_warn = 0, 0
    for f in files:
        rel = f.relative_to(S.ROOT)
        fm, body = S.split_frontmatter(f.read_text(encoding="utf-8"))
        if not isinstance(fm, dict):
            print(f"FAIL {rel}\n   - 缺少或无法解析 YAML frontmatter")
            failed += 1
            continue
        errs = check_frontmatter(fm, f, seen)
        berrs, warns = check_body(fm, body)
        errs += berrs
        if args.strict:
            errs += warns
            warns = []
        if args.links:
            errs += check_links([str(u) for u in fm.get("source_urls") or []])
        if errs:
            failed += 1
            print(f"FAIL {rel}")
            for e in errs:
                print(f"   - {e}")
        else:
            print(f"PASS {rel}" + (f"（{len(warns)} 条待人工核对）" if warns else ""))
        for w in warns:
            print(f"   ! {w}")
        n_warn += len(warns)

    pat_failed = 0
    for rel, errs in check_patterns(set(seen)):
        if errs:
            pat_failed += 1
            print(f"FAIL {rel}")
            for e in errs:
                print(f"   - {e}")
        else:
            print(f"PASS {rel}")

    link_failed = 0
    for rel, errs in check_relative_links():
        link_failed += 1
        print(f"FAIL {rel}")
        for e in errs:
            print(f"   - {e}")

    print(f"\n共 {len(files)} 个案例，通过 {len(files) - failed} 个，失败 {failed} 个；待人工核对 {n_warn} 条；"
          f"模式页失败 {pat_failed} 个；含失效相对链接的文件 {link_failed} 个")
    import datetime as _dt
    overdue = []
    for f in files:
        fm, _ = S.split_frontmatter(f.read_text(encoding="utf-8"))
        due = S.followup_due(fm) if isinstance(fm, dict) else None
        if due and due <= _dt.date.today():
            overdue.append(f"{fm.get('id')}（{due}）")
    if overdue:
        print("提示：以下案例的年度回访已到期 —— " + "、".join(overdue))
    if failed or pat_failed or link_failed:
        return 1
    if args.index:
        import export_data
        import export_index
        export_index.main()
        export_data.main()
    return 0


if __name__ == "__main__":
    sys.exit(main())
