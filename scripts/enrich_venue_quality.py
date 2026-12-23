#!/usr/bin/env python3
"""给线索池 candidates/pool.jsonl 回填期刊质量与原文语言（OpenAlex）。

用于 v3 之前已经进入线索池的条目：当时抓取时没有记录 venue_quality。
新抓取的条目由 fetch_candidates.py 直接写入，不需要再跑本脚本。

用法：
  python3 scripts/enrich_venue_quality.py            # 只补缺失的条目
  python3 scripts/enrich_venue_quality.py --all      # 全部重新查询
  python3 scripts/enrich_venue_quality.py --dry-run  # 只统计，不写回

之后运行 `python3 scripts/run_intake_pipeline.py --skip-fetch --skip-screen` 重建 POOL.md。
只用标准库；按 DOI 每 40 条一批查询，疑似劫持期刊会把 review_status 改为“已淘汰”。
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch_candidates import Fetcher, norm_doi, venue_quality  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
POOL = ROOT / "candidates" / "pool.jsonl"
FEEDS = ROOT / "sources" / "feeds.json"
API = "https://api.openalex.org/works"
BATCH = 40


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--all", action="store_true", help="全部重新查询")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    rows = [json.loads(l) for l in POOL.read_text(encoding="utf-8").splitlines() if l.strip()]
    ua = json.loads(FEEDS.read_text(encoding="utf-8")).get("user_agent", "ai-teaching-cases-intake")
    fx = Fetcher(ua, 30, lambda m: None)

    todo = [r for r in rows if norm_doi(r.get("doi")) and (args.all or not r.get("venue_quality"))]
    found: dict[str, dict] = {}
    errors = 0
    for i in range(0, len(todo), BATCH):
        dois = sorted({norm_doi(r["doi"]) for r in todo[i:i + BATCH]})
        params = {"filter": "doi:" + "|".join(dois), "per-page": str(BATCH),
                  "select": "doi,primary_location,language"}
        try:
            data = json.loads(fx.get(API + "?" + urllib.parse.urlencode(params), retries=3))
        except Exception as e:  # 单批失败不影响其他批
            errors += 1
            print(f"第 {i // BATCH + 1} 批查询失败：{e}", file=sys.stderr)
            continue
        for w in data.get("results", []):
            src = (w.get("primary_location") or {}).get("source") or {}
            found[norm_doi(w.get("doi"))] = {"venue_quality": venue_quality(src), "language": w.get("language")}
        time.sleep(0.3)

    tiers: dict[str, int] = {}
    hijacked = 0
    for r in rows:
        hit = found.get(norm_doi(r.get("doi")))
        if hit:
            r["venue_quality"] = hit["venue_quality"]
            if hit.get("language") and not r.get("language"):
                r["language"] = hit["language"]
            if hit["venue_quality"]["venue_tier"] == "疑似劫持" and r.get("review_status") == "待核实":
                r["review_status"] = "已淘汰"
                r["review_note"] = "OpenAlex 标记为疑似劫持期刊"
                hijacked += 1
        elif not r.get("venue_quality"):
            r["venue_quality"] = {"venue_tier": "未知"}
        t = r["venue_quality"]["venue_tier"]
        tiers[t] = tiers.get(t, 0) + 1

    if not args.dry_run:
        with open(POOL, "w", encoding="utf-8") as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    dist = "，".join(f"{k} {v}" for k, v in sorted(tiers.items(), key=lambda kv: -kv[1]))
    print(f"线索池 {len(rows)} 条，查询 {len(todo)} 条，命中 {len(found)}，失败批次 {errors}；"
          f"期刊分档：{dist}；因疑似劫持淘汰 {hijacked}" + ("（dry-run，未写回）" if args.dry_run else ""))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
