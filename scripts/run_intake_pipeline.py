#!/usr/bin/env python3
"""一键总控：抓取粗筛 → Qwen 两级初筛 → 更新候选线索池 pool.jsonl 与可读汇总 POOL.md。

用法：
  python3 scripts/run_intake_pipeline.py --days 30
  python3 scripts/run_intake_pipeline.py --days 7 --max-screen 70
  python3 scripts/run_intake_pipeline.py --skip-fetch --skip-screen   # 只用已有结果重建线索池

输出：
  candidates/raw/YYYY-MM-DD.jsonl        规则粗筛后的候选
  candidates/screened/YYYY-MM-DD.jsonl   Qwen 初筛结果
  candidates/pool.jsonl                 线索池（跨多次运行累积，保留人工审核状态）
  candidates/POOL.md                    可读汇总（高分候选 + 覆盖配额缺口）
  candidates/logs/pipeline-*.log        详细日志
终端只打印 1–2 行汇总。
"""
from __future__ import annotations

import argparse
import datetime as dt
import difflib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CAND = ROOT / "candidates"
POOL = CAND / "pool.jsonl"
POOL_MD = CAND / "POOL.md"
LOG_DIR = CAND / "logs"
SCRIPTS = ROOT / "scripts"

ARCHIVE_DAYS = 90  # 超过 90 天仍为“待核实”的线索自动归档

LATAM = {"巴西", "墨西哥", "哥伦比亚", "智利", "阿根廷", "秘鲁", "厄瓜多尔", "乌拉圭", "哥斯达黎加", "拉丁美洲", "拉美"}
GLOBAL_SOUTH = LATAM | {"尼日利亚", "肯尼亚", "印度", "印度尼西亚", "印尼", "巴基斯坦", "加纳", "孟加拉国", "菲律宾",
                        "越南", "南非", "埃及", "埃塞俄比亚", "坦桑尼亚", "乌干达", "卢旺达", "摩洛哥", "塞拉利昂",
                        "泰国", "马来西亚", "斯里兰卡", "尼泊尔"}
NORTH_AMERICA = {"美国", "加拿大"}
CHINA = {"中国", "中国香港", "香港", "中国台湾", "台湾", "中国澳门", "澳门"}
EUROPE_CONT = {"德国", "荷兰", "法国", "西班牙", "意大利", "瑞士", "奥地利", "比利时", "瑞典", "挪威", "丹麦", "芬兰",
               "葡萄牙", "波兰", "希腊", "捷克", "爱尔兰", "土耳其"}
JP_KR = {"日本", "韩国"}


def read_jsonl(p: Path) -> list[dict]:
    if not p.exists():
        return []
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def write_jsonl(p: Path, rows: list[dict]):
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def fm_of(path: Path) -> dict:
    txt = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---", txt, re.S)
    out = {}
    if m:
        for line in m.group(1).splitlines():
            mm = re.match(r"^(\w+):\s*(.*)$", line)
            if mm:
                out[mm.group(1)] = mm.group(2).strip().strip('"')
    out["_body"] = txt
    return out


NEG_HINT = re.compile(r"harm|损害|降低|下降|低于|参差|下滑|拐杖|负面|负向|顾虑|无效|未提升", re.I)
# 已人工判定含负向/中性/混合结果的正式案例（关键词判断可能漏判或误判，以此名单为准并与关键词结果取并集前先核对）
KNOWN_NEGATIVE_OR_MIXED = {"ATC-001", "ATC-007", "ATC-012", "ATC-013", "ATC-017", "ATC-019"}


TEACHER_IMPLEMENTERS = {"任课教师", "研究团队设计、教师实施"}


def teacher_impl(c: dict) -> bool:
    """普通任课教师在常规教学中实施（不含研究者本人兼任课教师）。候选线索用 Qwen 抽取的 implementer。"""
    imp = (c.get("evidence_detail") or {}).get("implementer") if isinstance(c.get("evidence_detail"), dict) else None
    return (imp or c.get("implementer")) in TEACHER_IMPLEMENTERS


def non_english_source(c: dict) -> bool:
    """原始出处不是英语。案例卡看 source_language；候选线索看 OpenAlex 的 language（ISO 代码）。"""
    sl = c.get("source_language")
    if sl:
        return "英语" not in str(sl)
    lang = c.get("language")
    return bool(lang) and len(str(lang)) <= 3 and str(lang).lower() != "en"


def coverage(cases: list[dict], pool_hi: list[dict]) -> list[dict]:
    n = len(cases) or 1

    def cnt(pred, rows):
        return sum(1 for c in rows if pred(c))

    def ev(c):
        e = c.get("evidence_level") or ""
        return ("随机对照" in e) or ("准实验" in e) or ("对照" in e)

    dims = [
        ("学段 K12", lambda c: c.get("stage") == "K12", 0.25, "min"),
        ("学段 高校", lambda c: c.get("stage") == "高校", 0.25, "min"),
        ("学段 终身学习", lambda c: c.get("stage") == "终身学习", 0.25, "min"),
        ("视角 教", lambda c: c.get("perspective") == "教", 0.25, "min"),
        ("视角 学", lambda c: c.get("perspective") == "学", 0.25, "min"),
        ("地区 中国（含港澳台）", lambda c: c.get("country_region") in CHINA, 0.20, "min"),
        ("地区 日本/韩国", lambda c: c.get("country_region") in JP_KR, 0.10, "min"),
        ("地区 欧洲大陆", lambda c: c.get("country_region") in EUROPE_CONT, 0.10, "min"),
        ("地区 全球南方", lambda c: c.get("country_region") in GLOBAL_SOUTH, 0.15, "min"),
        ("地区 拉美", lambda c: c.get("country_region") in LATAM, None, "info"),
        ("地区 北美", lambda c: c.get("country_region") in NORTH_AMERICA, 0.30, "max"),
        ("结果方向 负向或中性/混合", lambda c: bool(c.get("_negative")), 0.20, "min"),
        ("证据 对照评估（RCT/准实验）", ev, 0.30, "min"),
        # v3 新增：让案例库不只是“研究团队的论文合集”
        ("实施者 普通任课教师", teacher_impl, 0.30, "min"),
        ("原始资料 非英语", non_english_source, 0.15, "min"),
        ("证据 撤掉 AI 后测过", lambda c: (c.get("evidence_detail") or {}).get("tested_without_ai") == "是", None, "info"),
    ]
    # 学科多样性：任何单一学科占比不超过 30%
    subjects = sorted({c.get("subject_area") for c in cases if c.get("subject_area")})
    for s in subjects:
        dims.append((f"学科 {s}（单一学科上限）", lambda c, s=s: c.get("subject_area") == s, 0.30, "max"))
    rows = []
    for name, pred, target, kind in dims:
        k = cnt(pred, cases)
        share = k / n
        if kind == "min":
            gap = max(0.0, target - share)
            status = "缺口" if gap > 0.001 else "达标"
        elif kind == "max":
            gap = max(0.0, share - target)
            status = "超上限" if gap > 0.001 else "达标"
        else:
            gap, status = 0.0, "—"
        rows.append({"dimension": name, "count": k, "share": round(share, 3), "target": target, "kind": kind,
                     "status": status, "gap": round(gap, 3), "pool_high_matches": cnt(pred, pool_hi)})
    return rows


def load_cases() -> list[dict]:
    """优先用 atc_schema（PyYAML）读取完整 frontmatter，便于统计嵌套字段；没有 PyYAML 时退回简易解析。"""
    try:
        sys.path.insert(0, str(SCRIPTS))
        import atc_schema as S
        cases = [{k: v for k, v in c.items() if not k.startswith("_")} for c in S.load_cases()]
    except ImportError:
        cases = []
        for f in sorted((ROOT / "cases").glob("**/*.md")):
            c = fm_of(f)
            c.pop("_body", None)
            cases.append(c)
    for c in cases:
        c["_negative"] = c.get("id") in KNOWN_NEGATIVE_OR_MIXED
    return cases


def norm_title(t: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", " ", (t or "").lower())).strip()


def merge_pool(pool: list[dict], screened: list[dict], today: dt.date, log) -> tuple[list[dict], int, int]:
    by_id = {p["candidate_id"]: p for p in pool}
    titles = [(norm_title(p.get("title", "")), p) for p in pool]
    added = updated = 0
    for s in screened:
        s2 = s.get("stage2") or {}
        s1 = s.get("stage1") or {}
        rec = {
            "candidate_id": s["candidate_id"], "title": s.get("title"), "url": s.get("url"), "doi": s.get("doi"),
            "source_id": s.get("source_id"), "source_name": s.get("source_name"), "layer": s.get("layer"),
            "published": s.get("published"), "venue": s.get("venue"), "countries": s.get("countries"),
            "venue_quality": s.get("venue_quality"), "language": s.get("language"),
            "rule_score": s.get("rule_score"), "stage1_pass": s1.get("pass"), "stage1_why": s1.get("why"),
        }
        if s2:
            rec.update({k: s2.get(k) for k in ("is_real_case", "score", "source_tier", "stage", "perspective",
                                               "country_region", "outcome_direction", "completeness", "summary_zh",
                                               "design", "sample_n", "outcome_types", "tested_without_ai",
                                               "implementer", "subject_area", "evidence_score", "venue_check")})
            rec["screen_status"] = "已精判"
        else:
            rec.update({"score": None, "screen_status": "第一级淘汰" if s1 and not s1.get("pass") else "未精判"})
        old = by_id.get(rec["candidate_id"])
        if old is None:
            t = norm_title(rec["title"])
            for kt, kp in titles:
                if t and kt and (t == kt or (len(t) > 30 and difflib.SequenceMatcher(None, t, kt).ratio() >= 0.9)):
                    old = kp
                    break
        if old is None:
            rec["discovered"] = today.isoformat()
            rec["last_seen"] = today.isoformat()
            rec["review_status"] = "待核实" if rec["screen_status"] == "已精判" else "已淘汰"
            if rec["screen_status"] == "第一级淘汰":
                rec["review_note"] = "第一级粗判淘汰：" + (rec.get("stage1_why") or "")
            pool.append(rec)
            by_id[rec["candidate_id"]] = rec
            titles.append((norm_title(rec["title"]), rec))
            added += 1
        else:
            old["last_seen"] = today.isoformat()
            if rec["screen_status"] == "已精判" and old.get("screen_status") != "已精判":
                status = old.get("review_status")
                old.update({k: v for k, v in rec.items() if k != "candidate_id"})
                old["review_status"] = status if status not in (None, "已淘汰") else "待核实"
            updated += 1
    for p in pool:
        if p.get("review_status") == "待核实":
            try:
                d = dt.date.fromisoformat(p.get("discovered"))
                if (today - d).days > ARCHIVE_DAYS:
                    p["review_status"] = "已归档"
            except Exception:
                pass
    log(f"线索池：新增 {added}，更新 {updated}，总计 {len(pool)}")
    return pool, added, updated


def mark_already_cased(pool: list[dict], log) -> int:
    """线索已经写成正式案例卡时，把审核状态改为“已升级入库”并记下案例编号，避免重复深核。"""
    try:
        sys.path.insert(0, str(SCRIPTS))
        from fetch_candidates import load_existing_cases, matches_existing
    except ImportError:
        return 0
    existing = load_existing_cases()
    n = 0
    for p in pool:
        cid = matches_existing(p, existing)
        if cid and p.get("review_status") != "已升级入库":
            p["review_status"] = "已升级入库"
            p["case_id"] = cid
            n += 1
    log(f"线索池中已写成案例卡的条目：新标记 {n}")
    return n


def md_escape(s) -> str:
    return str(s or "").replace("|", "\\|").replace("\n", " ")


def build_md(pool: list[dict], cases: list[dict], run_info: dict, today: dt.date):
    scored = [p for p in pool if p.get("score") is not None and p.get("review_status") not in ("已淘汰", "已归档", "已升级入库")]
    scored.sort(key=lambda p: (-(p.get("score") or 0), -(p.get("rule_score") or 0)))
    hi = [p for p in scored if (p.get("score") or 0) >= 75]
    for p in pool:
        p["_negative"] = p.get("outcome_direction") in ("负向或中性", "混合")
    cov = coverage(cases, hi)
    L = ["# 候选线索池（POOL）\n"]
    L.append(f"- 更新日期：{today.isoformat()}（新加坡时间）")
    L.append(f"- 线索池总数：{len(pool)}；已精判且未淘汰：{len(scored)}；≥75 分：{len(hi)}")
    if run_info.get("line"):
        L.append("- 最近一次运行：" + run_info["line"])
    if run_info.get("usage"):
        u = run_info["usage"]["all"]
        L.append(f"- 最近一次 Qwen token：合计 {u['total_tokens']}（第一级 {run_info['usage']['stage1']['total_tokens']}，第二级 {run_info['usage']['stage2']['total_tokens']}，思考 token {u['reasoning_tokens']}）")
    L.append("- 线索池不等于正式案例：任何候选都要回到原始出处核实时间、地点、人员、覆盖面、做法、效果与局限后，才能写成案例卡。\n")

    L.append("## 覆盖配额缺口（对照已入库正式案例）\n")
    L.append(f"正式案例共 {len(cases)} 条。\n")
    L.append("| 维度 | 现有条数 | 现有占比 | 目标 | 状态 | ≥75 分候选中匹配数 |")
    L.append("|---|---|---|---|---|---|")
    for r in cov:
        tgt = "—" if r["target"] is None else (("≤" if r["kind"] == "max" else "≥") + f"{int(r['target'] * 100)}%")
        L.append(f"| {r['dimension']} | {r['count']} | {r['share'] * 100:.0f}% | {tgt} | {r['status']} | {r['pool_high_matches']} |")
    gaps = sorted([r for r in cov if r["status"] in ("缺口", "超上限")], key=lambda r: -r["gap"])
    if gaps:
        L.append("\n**优先补采方向**：" + "；".join(f"{g['dimension']}（{g['status']}，差 {g['gap'] * 100:.0f} 个百分点）" for g in gaps))
    L.append("")

    L.append("## 高分候选（按分数降序）\n")
    L.append("“启发分”是 Qwen 对教学设计启发价值的打分（0–100）；“证据”是按 SCHEMA.md §5 同一规则从摘要估算的证据强度（0–5，"
             "摘要信息不全时偏低）；“期刊”标 ⚠ 表示 OpenAlex 显示该期刊不在 DOAJ、核心名单或任何国家期刊名单中，深核前请先确认期刊可靠。\n")
    L.append("| # | 启发分 | 证据 | 期刊 | 标题 | 学段 | 视角 | 国家/地区 | 实施者 | 结果方向 | 信源等级 | 来源渠道 | 审核状态 | 链接 |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for i, p in enumerate(scored[:40], 1):
        vq = (p.get("venue_quality") or {}).get("venue_tier") or "未知"
        vflag = "⚠" if vq == "待人工核查" else ("—" if vq == "未知" else vq)
        ev = p.get("evidence_score")
        L.append("| " + " | ".join([str(i), str(p.get("score")), "—" if ev is None else str(ev), vflag,
                                     md_escape(p.get("title")), md_escape(p.get("stage")),
                                     md_escape(p.get("perspective")), md_escape(p.get("country_region")),
                                     md_escape(p.get("implementer") or "—"),
                                     md_escape(p.get("outcome_direction")), md_escape(p.get("source_tier")),
                                     md_escape(p.get("source_name")), md_escape(p.get("review_status")),
                                     p.get("url") or ""]) + " |")
    L.append("\n### 高分候选一句话摘要\n")
    for i, p in enumerate(scored[:40], 1):
        comp = p.get("completeness") or {}
        flags = "、".join(k for k, v in (("时间", comp.get("time")), ("地点", comp.get("place")), ("规模", comp.get("scale")),
                                       ("做法", comp.get("method")), ("效果", comp.get("outcome")), ("局限", comp.get("limitation"))) if v)
        L.append(f"{i}. **{p.get('score')}** {md_escape(p.get('title'))} — {md_escape(p.get('summary_zh'))}（摘要中提及：{flags or '无'}）")
    rej = [p for p in pool if p.get("screen_status") == "第一级淘汰"]
    done = sorted((p.get("case_id"), p.get("title")) for p in pool if p.get("review_status") == "已升级入库")
    L.append(f"\n## 其他\n\n- 第一级粗判淘汰：{len(rej)} 条（保留在 pool.jsonl，便于复查误杀）。")
    if done:
        L.append(f"- 已写成正式案例卡：{len(done)} 条（" + "、".join(c for c, _ in done) + "），不再列入高分候选。")
    L.append("- 完整字段见 candidates/pool.jsonl；Notion「候选线索池」同步其中的高分候选。")
    return "\n".join(L) + "\n", cov


def run(cmd: list[str], log) -> tuple[int, str]:
    log("$ " + " ".join(cmd))
    p = subprocess.run(cmd, capture_output=True, text=True, cwd=str(ROOT))
    log(p.stdout.strip())
    if p.stderr.strip():
        log("stderr: " + p.stderr.strip()[-3000:])
    return p.returncode, p.stdout.strip()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--days", type=int, default=30)
    ap.add_argument("--max-screen", type=int, default=70, help="送 Qwen 第一级的候选上限（建议 60–80）")
    ap.add_argument("--stage2-max", type=int, default=50)
    ap.add_argument("--skip-fetch", action="store_true")
    ap.add_argument("--skip-screen", action="store_true")
    ap.add_argument("--date", help="日期标签，默认今天")
    args = ap.parse_args()

    today = dt.date.today()
    tag = args.date or today.isoformat()
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    log_path = LOG_DIR / f"pipeline-{dt.datetime.now():%Y%m%d-%H%M%S}.log"
    logf = open(log_path, "a", encoding="utf-8")

    def log(msg):
        logf.write(f"{dt.datetime.now():%H:%M:%S} {msg}\n")
        logf.flush()

    raw = CAND / "raw" / f"{tag}.jsonl"
    screened_p = CAND / "screened" / f"{tag}.jsonl"
    fetch_line = screen_line = ""
    if not args.skip_fetch:
        rc, fetch_line = run([sys.executable, str(SCRIPTS / "fetch_candidates.py"), "--days", str(args.days),
                              "--date", tag, "--log", str(log_path)], log)
        if rc != 0 and not raw.exists():
            print(f"抓取失败，详见 {log_path.relative_to(ROOT)}")
            return 1
    if not args.skip_screen:
        rc, screen_line = run([sys.executable, str(SCRIPTS / "screen_candidates.py"), "--input", str(raw),
                               "--max", str(args.max_screen), "--stage2-max", str(args.stage2_max),
                               "--out", str(screened_p), "--log", str(log_path)], log)

    screened = read_jsonl(screened_p)
    pool = read_jsonl(POOL)
    pool, added, updated = merge_pool(pool, screened, today, log)
    usage = None
    up = screened_p.with_suffix(".usage.json")
    if up.exists():
        usage = json.loads(up.read_text(encoding="utf-8")).get("usage")
    cases = load_cases()
    n_in = mark_already_cased(pool, log)
    md, cov = build_md(pool, cases, {"line": " ｜ ".join(x for x in (fetch_line, screen_line) if x), "usage": usage}, today)
    POOL_MD.write_text(md, encoding="utf-8")
    for p in pool:
        p.pop("_negative", None)
    write_jsonl(POOL, pool)
    hi = sum(1 for p in pool if (p.get("score") or 0) >= 75 and p.get("review_status") == "待核实")
    gaps = [r["dimension"] for r in sorted(cov, key=lambda r: -r["gap"]) if r["status"] in ("缺口", "超上限")]
    summary = {"fetch": fetch_line, "screen": screen_line, "pool_added": added, "pool_total": len(pool),
               "pool_high_pending": hi, "gaps": gaps, "log": str(log_path.relative_to(ROOT))}
    (CAND / "last_run.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    log("总控汇总：" + json.dumps(summary, ensure_ascii=False))
    logf.close()
    if fetch_line:
        print(fetch_line)
    print((screen_line + "；" if screen_line else "") + f"线索池新增 {added}，共 {len(pool)}，≥75 分待核实 {hi}；详见 candidates/POOL.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
