#!/usr/bin/env python3
"""核查辅助：在原始出处全文里定位案例卡中的关键数字，给“关键数字定位”提供页码线索。

做法：
  1. 从案例卡的「实证效果与关键数据」小节（可用 --section 换成别的小节）抽出数字（如 0.21、48%、303、44.4%）。
  2. 在原始出处的纯文本里逐页查找（PDF 用 pdftotext 转换，页与页之间以换页符 \\f 分隔）。
  3. 打印每个数字出现在哪几页，以及第一处上下文，供人工确认后写进案例卡。

它只给线索，不做判断：同一个数字可能在多处出现，也可能是四舍五入后的写法。
找不到的数字要回到原文人工核对，不能直接写进“关键数字定位”。

用法：
  python3 scripts/locate_numbers.py cases/higher-ed/018-*.md --source /path/to/dp18513.pdf
  python3 scripts/locate_numbers.py cases/k12/007-*.md --source paper.txt --section 踩坑
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

NUM_RE = re.compile(r"(?<![\w.])[-−+]?\d+(?:[.,]\d+)?\s*%?")


def pages_of(source: Path) -> list[str]:
    if source.suffix.lower() == ".pdf":
        out = subprocess.run(["pdftotext", "-enc", "UTF-8", str(source), "-"], capture_output=True, text=True)
        if out.returncode != 0:
            sys.exit(f"pdftotext 失败：{out.stderr[:200]}")
        text = out.stdout
    else:
        text = source.read_text(encoding="utf-8", errors="ignore")
    return text.split("\f")


def section_text(card: Path, keyword: str) -> str:
    body = card.read_text(encoding="utf-8")
    m = re.search(r"^## [^\n]*" + re.escape(keyword) + r"[^\n]*\n(.*?)(?=^## |\Z)", body, re.S | re.M)
    return m.group(1) if m else ""


def variants(tok: str) -> list[str]:
    t = tok.replace("−", "-").replace(" ", "").lstrip("+")
    core = t.rstrip("%")
    out = {t, core}
    if core.startswith("0."):
        out.add(core[1:])  # 0.21 → .21
    if core.startswith("-"):
        out.add(core[1:])
    return sorted(out, key=len, reverse=True)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("card", type=Path)
    ap.add_argument("--source", type=Path, required=True, help="原始出处 PDF 或纯文本")
    ap.add_argument("--section", default="实证效果", help="从哪个小节抽数字（按标题关键词匹配）")
    ap.add_argument("--min-len", type=int, default=2, help="忽略长度小于此值的数字（默认 2，过滤 1、2 这类）")
    args = ap.parse_args()

    pages = pages_of(args.source)
    text = section_text(args.card, args.section)
    if not text:
        sys.exit(f"案例卡里没有找到包含“{args.section}”的小节")
    toks = []
    for m in NUM_RE.finditer(text):
        tok = m.group(0).strip()
        if len(tok.rstrip("%")) >= args.min_len and tok not in toks:
            toks.append(tok)
    print(f"{args.card.name}：从「{args.section}」抽出 {len(toks)} 个数字；出处共 {len(pages)} 页\n")
    missing = []
    for tok in toks:
        hits = []
        for i, pg in enumerate(pages, 1):
            for v in variants(tok):
                if re.search(r"(?<![\d.])" + re.escape(v) + r"(?!\d)", pg):
                    hits.append((i, v, pg))
                    break
        if not hits:
            missing.append(tok)
            continue
        i, v, pg = hits[0]
        j = pg.find(v)
        ctx = re.sub(r"\s+", " ", pg[max(0, j - 70): j + 70])
        print(f"{tok:>10}  页 {', '.join(str(h[0]) for h in hits[:8])}{' …' if len(hits) > 8 else ''}")
        print(f"{'':>10}  「…{ctx}…」")
    if missing:
        print("\n未在出处中找到（需人工核对，可能是换算、四舍五入或写法不同）：" + "、".join(missing))
    return 0


if __name__ == "__main__":
    sys.exit(main())
