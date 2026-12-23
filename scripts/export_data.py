#!/usr/bin/env python3
"""导出开放数据集：data/cases.json 与 data/patterns.json。

每条案例包含 frontmatter 的结构化字段、自动计算的证据强度、中英文速读卡、回访到期日和 GitHub 链接；
网站的案例浏览器直接读取 data/cases.json。数据集采用 CC BY 4.0 许可，见 data/README.md。

用法：python3 scripts/export_data.py
"""
from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import atc_schema as S  # noqa: E402

REPO_URL = "https://github.com/oMygpt/ai-teaching-cases"
DATA_DIR = S.ROOT / "data"
DROP = {"notion_page_id"}


def jsonable(v):
    if isinstance(v, (dt.date, dt.datetime)):
        return v.isoformat()[:10]
    if isinstance(v, dict):
        return {k: jsonable(x) for k, x in v.items()}
    if isinstance(v, list):
        return [jsonable(x) for x in v]
    return v


def case_record(c: dict) -> dict:
    rec = {k: jsonable(v) for k, v in c.items() if not k.startswith("_") and k not in DROP}
    rec["evidence_score"] = c["_evidence_score"]
    rec["quick_card_zh"] = S.quick_card(c["_body"], "zh")
    rec["quick_card_en"] = S.quick_card(c["_body"], "en")
    due = S.followup_due(c)
    rec["followup_due"] = due.isoformat() if due else None
    rec["path"] = c["_path"]
    rec["url"] = f"{REPO_URL}/blob/main/{c['_path']}"
    rec["en"] = {
        "stage": S.en(c.get("stage")), "perspective": S.en(c.get("perspective")), "ai_role": S.en(c.get("ai_role")),
        "deployment_mode": S.en(c.get("deployment_mode")), "evidence_level": S.en(c.get("evidence_level")),
        "subject_area": S.en(c.get("subject_area")), "country_region": S.country_en(c.get("country_region")),
        "model_era": S.en(c.get("model_era")),
        "cost_access": S.en((c.get("practicality") or {}).get("cost_access")),
        "implementer": S.en((c.get("evidence_detail") or {}).get("implementer")),
        "tested_without_ai": S.en((c.get("evidence_detail") or {}).get("tested_without_ai")),
    }
    return rec


def main() -> None:
    cases, pats = S.load_cases(), S.load_patterns()
    DATA_DIR.mkdir(exist_ok=True)
    meta = {"schema_version": S.SCHEMA_VERSION, "license": "CC-BY-4.0", "source": REPO_URL}
    (DATA_DIR / "cases.json").write_text(
        json.dumps({**meta, "count": len(cases), "cases": [case_record(c) for c in cases]}, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8")
    prec = [{k: jsonable(v) for k, v in p.items() if not k.startswith("_")} | {"path": p["_path"], "url": f"{REPO_URL}/blob/main/{p['_path']}"}
            for p in pats]
    (DATA_DIR / "patterns.json").write_text(
        json.dumps({**meta, "count": len(prec), "patterns": prec}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"已导出 data/cases.json（{len(cases)} 条）与 data/patterns.json（{len(prec)} 条）")


if __name__ == "__main__":
    main()
