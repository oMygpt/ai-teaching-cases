#!/usr/bin/env python3
"""自动抓取 + 规则粗筛 + 去重，输出 candidates/raw/YYYY-MM-DD.jsonl。

信源配置：sources/feeds.json
用法：
  python3 scripts/fetch_candidates.py --days 30
  python3 scripts/fetch_candidates.py --days 7 --only openalex,arxiv
  python3 scripts/fetch_candidates.py --days 30 --log candidates/logs/fetch.log

特点：
  - 只用 Python 标准库（urllib + xml.etree），不依赖第三方包。
  - 单个信源超时、403/429、解析失败只记录失败，不中断其他信源。
  - 粗筛：技术词 ∩ 场景词；排除综述/系统评价/文献计量/撤稿/纯模型测评/疑似劫持期刊。
  - 期刊质量：OpenAlex 记录附 venue_quality（is_core、is_in_doaj、is_suspected_hijacked、listed_in），
    分为 已收录 / 待人工核查 / 预印本/仓储 / 疑似劫持 / 未知。
  - 去重：DOI、规范化 URL、arXiv 号、标题相似度；排除 cases/**/*.md 中已入库案例。
  - 终端只打印一行汇总；详细过程写入日志文件。
"""
from __future__ import annotations

import argparse
import datetime as dt
import difflib
import hashlib
import html
import json
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FEEDS = ROOT / "sources" / "feeds.json"
RAW_DIR = ROOT / "candidates" / "raw"
LOG_DIR = ROOT / "candidates" / "logs"

# ---------------------------------------------------------------- 关键词规则
TECH_TERMS = [
    r"\bA\.?I\.?\b", r"artificial intelligence", r"\bgen(?:erative)?[- ]?ai\b", r"generative artificial",
    r"large language model", r"\bLLMs?\b", r"chat\s?gpt", r"\bGPT-?\d", r"copilot", r"gemini", r"claude",
    r"deepseek", r"\bchatbots?\b", r"intelligent tutor", r"ai tutor", r"ai[- ]assisted", r"ai[- ]powered",
    r"ai[- ]generated", r"ai[- ]driven", r"ai feedback", r"ai agent", r"conversational agent",
    r"machine learning", r"khanmigo", r"cogniti", r"notebooklm", r"duolingo max",
    r"人工智能", r"大模型", r"生成式", r"智能体", r"生成AI", r"生成 AI", r"人工知能", r"생성형",
]
SCENE_TERMS = [
    r"student", r"teacher", r"classroom", r"learner", r"learning", r"teach", r"course", r"school",
    r"pupil", r"k-?12", r"undergraduate", r"graduate", r"lecture", r"homework", r"lesson", r"grading",
    r"assessment", r"feedback", r"tutor", r"curriculum", r"education", r"pedagog", r"instruction",
    r"faculty", r"instructor", r"university", r"college", r"writing", r"programming", r"mooc",
    r"adult", r"language learn", r"self-directed", r"training",
    r"学生", r"教师", r"老师", r"课堂", r"教学", r"学习", r"课程", r"学校", r"教育", r"备课", r"批改",
    r"授業", r"学習", r"교육", r"학습",
]
REVIEW_TERMS = [
    r"systematic review", r"scoping review", r"literature review", r"meta-?analy", r"bibliometric",
    r"\breview of\b", r"\ba review\b", r"\breviews\b", r"umbrella review", r"narrative review",
    r"综述", r"文献计量", r"元分析",
]
BENCH_TERMS = [
    r"benchmark", r"\bdataset\b", r"leaderboard", r"performance of (?:llms|large language models|gpt)",
    r"evaluating (?:llms|large language models) on", r"\bllms? (?:on|for) (?:solving|answering)",
]
EVIDENCE_TERMS = [
    r"randomi[sz]ed", r"\brct\b", r"control(?:led)? group", r"quasi-?experiment", r"field experiment",
    r"experiment", r"pre-?post", r"learning outcomes?", r"achievement", r"test scores?", r"trial",
    r"classroom", r"empirical", r"case study", r"evaluation", r"intervention", r"pilot",
]
NEGATIVE_TERMS = [
    r"harm", r"detriment", r"dependen", r"over-?reliance", r"undermine", r"impair", r"offloading",
    r"metacognitive laziness", r"reduced", r"decline", r"no significant", r"mixed", r"challenge",
    r"risk", r"concern", r"fail",
]
RETRACT_TERMS = [r"retract", r"withdrawn", r"撤稿"]

TECH_RE = re.compile("|".join(TECH_TERMS), re.I)
SCENE_RE = re.compile("|".join(SCENE_TERMS), re.I)
REVIEW_RE = re.compile("|".join(REVIEW_TERMS), re.I)
BENCH_RE = re.compile("|".join(BENCH_TERMS), re.I)
EVID_RE = re.compile("|".join(EVIDENCE_TERMS), re.I)
NEG_RE = re.compile("|".join(NEGATIVE_TERMS), re.I)
RETRACT_RE = re.compile("|".join(RETRACT_TERMS), re.I)

GAP_HINTS = {
    "japan_korea": re.compile(r"japan|japanese|korea|日本|韓国|한국", re.I),
    "latin_america": re.compile(r"brazil|brasil|mexic|colombia|chile|argentin|peru|latin america|américa latina", re.I),
    "teacher_side": re.compile(r"teacher|lesson plan|grading|professional development|instructor|faculty|教师|备课", re.I),
    "lifelong": re.compile(r"adult|lifelong|self-directed|language learn|professional|workplace|mooc|informal", re.I),
    "k12": re.compile(r"k-?12|primary|secondary|high school|middle school|pupil|elementary|小学|中学", re.I),
    "china": re.compile(r"china|chinese|hong kong|taiwan|中国", re.I),
    "global_south": re.compile(r"nigeria|kenya|india|indonesia|pakistan|ghana|bangladesh|philippin|vietnam|africa|sierra leone|uganda|rwanda|ethiopia|tanzania|egypt|morocco", re.I),
}


def clean_text(s: str | None) -> str:
    if not s:
        return ""
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def norm_title(t: str) -> str:
    t = html.unescape(t or "").lower()
    t = re.sub(r"[^\w\s]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def norm_doi(d: str | None) -> str:
    if not d:
        return ""
    d = d.strip().lower()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
    d = re.sub(r"^doi:\s*", "", d)
    return d if d.startswith("10.") else ""


def norm_url(u: str | None) -> str:
    if not u:
        return ""
    try:
        p = urllib.parse.urlsplit(u.strip())
    except ValueError:
        return u.strip().lower()
    host = (p.netloc or "").lower().removeprefix("www.")
    path = (p.path or "").rstrip("/")
    q = [(k, v) for k, v in urllib.parse.parse_qsl(p.query) if not k.lower().startswith(("utm_", "dgcid", "af"))]
    qs = urllib.parse.urlencode(q)
    return f"{host}{path}" + (f"?{qs}" if qs else "")


ARXIV_RE = re.compile(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})", re.I)
ARXIV_DOI_RE = re.compile(r"10\.48550/arxiv\.(\d{4}\.\d{4,5})", re.I)


def arxiv_id(*vals: str | None) -> str:
    for v in vals:
        if not v:
            continue
        m = ARXIV_RE.search(v) or ARXIV_DOI_RE.search(v)
        if m:
            return m.group(1)
    return ""


# ---------------------------------------------------------------- 期刊质量（OpenAlex source 字段）
def venue_quality(source: dict | None) -> dict:
    """把 OpenAlex primary_location.source 归成几档，供筛选和人工核查使用。

    - 疑似劫持：is_suspected_hijacked 为真，直接排除。
    - 已收录：is_core、is_in_doaj 或 listed_in 非空（进入至少一个国家/机构期刊名单）。
    - 预印本/仓储：source.type 为 repository。
    - 待人工核查：期刊或会议，但不在上述任一名单。
    - 未知：没有 source 信息（RSS、机构博客等）。
    """
    if not source:
        return {"venue_tier": "未知"}
    listed = source.get("listed_in") or []
    info = {
        "is_core": bool(source.get("is_core")),
        "is_in_doaj": bool(source.get("is_in_doaj")),
        "is_suspected_hijacked": bool(source.get("is_suspected_hijacked")),
        "listed_in_n": len(listed),
        "source_type": source.get("type") or "",
    }
    if info["is_suspected_hijacked"]:
        tier = "疑似劫持"
    elif info["is_core"] or info["is_in_doaj"] or listed:
        tier = "已收录"
    elif info["source_type"] == "repository":
        tier = "预印本/仓储"
    else:
        tier = "待人工核查"
    info["venue_tier"] = tier
    return info


# ---------------------------------------------------------------- HTTP
class Fetcher:
    def __init__(self, ua: str, timeout: int, log):
        self.ua = ua
        self.timeout = timeout
        self.log = log

    def get(self, url: str, retries: int = 2, timeout: int | None = None) -> bytes:
        last = None
        for attempt in range(retries + 1):
            try:
                req = urllib.request.Request(url, headers={
                    "User-Agent": self.ua,
                    "Accept": "application/rss+xml, application/atom+xml, application/json, text/xml, */*",
                })
                with urllib.request.urlopen(req, timeout=timeout or self.timeout) as r:
                    return r.read()
            except urllib.error.HTTPError as e:
                last = f"HTTP {e.code}"
                if e.code in (429, 500, 502, 503, 504) and attempt < retries:
                    time.sleep(2 + 3 * attempt)
                    continue
                break
            except Exception as e:  # timeout, DNS, SSL
                last = f"{type(e).__name__}: {e}"
                if attempt < retries:
                    time.sleep(2 + 2 * attempt)
                    continue
        raise RuntimeError(last or "unknown error")


# ---------------------------------------------------------------- 日期
def parse_date(s: str | None) -> dt.date | None:
    if not s:
        return None
    s = s.strip()
    try:
        from email.utils import parsedate_to_datetime
        return parsedate_to_datetime(s).date()
    except Exception:
        pass
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", s)
    if m:
        try:
            return dt.date(int(m[1]), int(m[2]), int(m[3]))
        except ValueError:
            return None
    m = re.match(r"(\d{4})(\d{2})(\d{2})$", s)
    if m:
        try:
            return dt.date(int(m[1]), int(m[2]), int(m[3]))
        except ValueError:
            return None
    return None


def local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def parse_feed(body: bytes) -> list[dict]:
    text = body.lstrip(b"\xef\xbb\xbf \r\n\t")
    root = ET.fromstring(text)
    items = []
    for el in root.iter():
        if local(el.tag) not in ("item", "entry"):
            continue
        rec: dict = {"title": "", "link": "", "summary": "", "date": None, "doi": "", "authors": []}
        for c in el:
            t = local(c.tag)
            if t == "title":
                rec["title"] = clean_text("".join(c.itertext()))
            elif t == "link":
                href = c.get("href") or (c.text or "")
                if href and (not rec["link"] or c.get("rel") in (None, "alternate")):
                    rec["link"] = href.strip()
            elif t in ("description", "summary", "encoded") and not rec["summary"]:
                rec["summary"] = clean_text("".join(c.itertext()))
            elif t == "content" and len(clean_text("".join(c.itertext()))) > len(rec["summary"]):
                rec["summary"] = clean_text("".join(c.itertext()))
            elif t in ("pubDate", "published", "updated", "date") and rec["date"] is None:
                rec["date"] = parse_date(c.text)
            elif t in ("doi", "identifier"):
                v = (c.text or "").strip()
                if "prism" in c.tag or t == "doi":
                    rec["doi"] = norm_doi(v) or rec["doi"]
                elif v.startswith("10."):
                    rec["doi"] = norm_doi(v)
            elif t == "creator":
                rec["authors"].append(clean_text(c.text))
            elif t == "guid" and not rec["doi"]:
                rec["doi"] = norm_doi(c.text)
        if not rec["doi"]:
            m = re.search(r"doi\.org/(10\.\d{4,9}/[^\s?#]+)", rec["link"])
            if m:
                rec["doi"] = norm_doi(m.group(1))
        items.append(rec)
    return items


def invert_abstract(inv: dict | None) -> str:
    if not inv:
        return ""
    pos = []
    for word, idxs in inv.items():
        for i in idxs:
            pos.append((i, word))
    pos.sort()
    return " ".join(w for _, w in pos)


# ---------------------------------------------------------------- 各信源
def src_rss(src, fx: Fetcher, since: dt.date, log) -> list[dict]:
    body = fx.get(src["url"])
    out = []
    for it in parse_feed(body):
        d = it["date"]
        if d is None and src.get("undated_policy") != "keep":
            pass
        if d is not None and d < since:
            continue
        out.append({
            "title": it["title"], "abstract": it["summary"][:3000], "url": it["link"],
            "doi": it["doi"], "published": d.isoformat() if d else None,
            "date_unknown": d is None, "authors": it["authors"][:10],
        })
    return out


def src_openalex(src, fx: Fetcher, since: dt.date, log) -> list[dict]:
    out, errors = [], []
    select = "id,doi,title,publication_date,type,is_retracted,abstract_inverted_index,authorships,primary_location,ids,language"
    for q in src["queries"]:
        filt = f"from_publication_date:{since.isoformat()},is_retracted:false,{q['filter']}"
        if q.get("primary_subfield"):
            filt += f",primary_topic.subfield.id:{q['primary_subfield']}"
        params = {"filter": filt, "per-page": str(src.get("per_query", 100)), "select": select,
                  "sort": "publication_date:desc"}
        url = src["base"] + "?" + urllib.parse.urlencode(params)
        try:
            data = json.loads(fx.get(url, retries=3))
        except Exception as e:
            errors.append(f"{q['name']}: {e}")
            log(f"  openalex 子查询失败 {q['name']}: {e}")
            continue
        n = 0
        for w in data.get("results", []):
            countries, insts = [], []
            for a in w.get("authorships") or []:
                for i in a.get("institutions") or []:
                    if i.get("country_code") and i["country_code"] not in countries:
                        countries.append(i["country_code"])
                    if i.get("display_name") and i["display_name"] not in insts:
                        insts.append(i["display_name"])
            loc = w.get("primary_location") or {}
            source = loc.get("source") or {}
            venue = source.get("display_name") or ""
            doi = norm_doi(w.get("doi"))
            link = w.get("doi") or loc.get("landing_page_url") or w.get("id")
            out.append({
                "title": clean_text(w.get("title")), "abstract": invert_abstract(w.get("abstract_inverted_index"))[:3000],
                "url": link, "doi": doi, "published": w.get("publication_date"),
                "work_type": w.get("type"), "is_retracted": str(w.get("is_retracted")).lower() == "true",
                "countries": countries[:8], "institutions": insts[:5], "venue": venue,
                "language": w.get("language"), "query": q["name"], "priority": q.get("priority", 1),
                "openalex_id": (w.get("id") or "").rsplit("/", 1)[-1],
                "venue_quality": venue_quality(source),
            })
            n += 1
        log(f"  openalex 子查询 {q['name']}: 命中 {data.get('meta', {}).get('count')}，取回 {n}")
        time.sleep(0.3)
    if errors and not out:
        raise RuntimeError("; ".join(errors)[:300])
    return out


def src_arxiv(src, fx: Fetcher, since: dt.date, log) -> list[dict]:
    today = dt.date.today()
    q = ('(cat:cs.CY OR cat:cs.HC) AND (abs:"large language model" OR abs:"large language models" OR abs:LLM '
         'OR abs:ChatGPT OR abs:"generative AI" OR abs:"artificial intelligence" OR abs:chatbot) AND '
         f'submittedDate:[{since:%Y%m%d}0000 TO {today:%Y%m%d}2359]')
    params = {"search_query": q, "sortBy": "submittedDate", "sortOrder": "descending",
              "max_results": str(src.get("max_results", 400))}
    try:
        body = fx.get(src["url"] + "?" + urllib.parse.urlencode(params), retries=2, timeout=90)
    except Exception as e:
        log(f"  arxiv API 失败（{e}），改用 RSS（仅最近一次公告）")
        return src_rss({"url": src["rss_fallback"]}, fx, since, log)
    root = ET.fromstring(body)
    ns = {"a": "http://www.w3.org/2005/Atom"}
    out = []
    for e in root.findall("a:entry", ns):
        title = clean_text(e.findtext("a:title", default="", namespaces=ns))
        if title.lower().startswith("error"):
            continue
        link = e.findtext("a:id", default="", namespaces=ns).replace("http://", "https://")
        pub = e.findtext("a:published", default="", namespaces=ns)
        d = parse_date(pub)
        out.append({"title": title, "abstract": clean_text(e.findtext("a:summary", default="", namespaces=ns))[:3000],
                    "url": link, "doi": norm_doi(e.findtext("{http://arxiv.org/schemas/atom}doi", default="")),
                    "published": d.isoformat() if d else None, "work_type": "preprint"})
    return out


def src_osf(src, fx: Fetcher, since: dt.date, log) -> list[dict]:
    out, url, pages = [], src["url"], 0
    while url and pages < src.get("max_pages", 15):
        data = json.loads(fx.get(url))
        pages += 1
        stop = False
        for p in data.get("data", []):
            a = p.get("attributes", {})
            d = parse_date(a.get("date_published"))
            if d and d < since:
                stop = True
                continue
            if a.get("date_withdrawn"):
                continue
            out.append({"title": clean_text(a.get("title")), "abstract": clean_text(a.get("description"))[:3000],
                        "url": (p.get("links") or {}).get("html") or f"https://osf.io/{p.get('id')}",
                        "doi": norm_doi(a.get("doi")), "published": d.isoformat() if d else None,
                        "work_type": "preprint"})
        if stop:
            break
        url = (data.get("links") or {}).get("next")
        time.sleep(0.3)
    return out


def src_eric(src, fx: Fetcher, since: dt.date, log) -> list[dict]:
    out, errors = [], []
    for s in src.get("searches", []):
        params = {"search": s, "rows": str(src.get("rows", 200)), "format": "json"}
        try:
            data = json.loads(fx.get(src["url"] + "?" + urllib.parse.urlencode(params),
                                     retries=src.get("retries", 3), timeout=45))
        except Exception as e:
            errors.append(f"{s}: {e}")
            log(f"  ERIC 查询失败 {s}: {e}")
            continue
        for doc in (data.get("response") or {}).get("docs", []):
            year = doc.get("publicationdateyear")
            # ERIC 只给年份；保留近两个年份的记录
            if year and int(year) < since.year:
                continue
            out.append({"title": clean_text(doc.get("title")), "abstract": clean_text(doc.get("description"))[:3000],
                        "url": f"https://eric.ed.gov/?id={doc.get('id')}", "doi": "",
                        "published": f"{year}" if year else None, "date_unknown": True,
                        "authors": (doc.get("author") or [])[:10], "work_type": ",".join(doc.get("publicationtype") or [])})
        time.sleep(0.5)
    if errors and not out:
        raise RuntimeError("; ".join(errors)[:300])
    return out


def src_paperdaily(src, fx: Fetcher, since: dt.date, log) -> list[dict]:
    """只读调用本地 PaperDaily CLI 的 field 列表；绝不使用 --synth（收费/限量问答）。"""
    cli = Path(src["cli"])
    if not cli.exists():
        raise RuntimeError("PaperDaily CLI 不存在，跳过")
    days = (dt.date.today() - since).days + 1
    cmd = [sys.executable, str(cli), "field", src.get("topic", "T14414"), "--days", str(days),
           "--limit", str(src.get("limit", 100)), "--no-extraction", "--no-synth", "--json"]
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=180, cwd=str(cli.parent.parent))
    if p.returncode != 0:
        raise RuntimeError(f"PaperDaily CLI 退出码 {p.returncode}")
    data = json.loads(p.stdout)
    out = []
    for it in data.get("items", []):
        doi = norm_doi(it.get("doi"))
        ax = it.get("arxiv_id") or it.get("verified_arxiv_id")
        url = f"https://doi.org/{doi}" if doi else (f"https://arxiv.org/abs/{ax}" if ax else (it.get("external_full_text_url") or ""))
        out.append({"title": clean_text(it.get("title")),
                    "abstract": clean_text(it.get("abstract") or it.get("tldr_en") or "")[:3000],
                    "url": url, "doi": doi, "published": it.get("publication_date"),
                    "venue": it.get("venue_name") or "", "openalex_id": it.get("id")})
    return out


HANDLERS = {"rss": src_rss, "openalex": src_openalex, "arxiv": src_arxiv, "osf": src_osf,
            "eric": src_eric, "paperdaily": src_paperdaily}


# ---------------------------------------------------------------- 已入库案例
def load_existing_cases() -> list[dict]:
    cases = []
    for f in sorted((ROOT / "cases").glob("**/*.md")):
        txt = f.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---", txt, re.S)
        fm = m.group(1) if m else ""
        cid = (re.search(r"^id:\s*(\S+)", fm, re.M) or [None, f.stem])[1]
        titles = []
        for key in ("title_en", "title"):
            mm = re.search(rf"^{key}:\s*(.+)$", fm, re.M)
            if mm:
                t = mm.group(1).strip().strip('"')
                t = re.sub(r"\s*\([^()]*\d{4}[^()]*\)\s*$", "", t)
                titles.append(t)
        urls = re.findall(r"https?://[^\s)\]>\"']+", txt)
        cases.append({"id": cid, "titles": titles, "urls": {norm_url(u) for u in urls},
                      "dois": {norm_doi(u) for u in urls if "doi.org/" in u} - {""},
                      "arxiv": {arxiv_id(u) for u in urls} - {""}})
    return cases


def matches_existing(rec: dict, cases: list[dict]) -> str | None:
    u = norm_url(rec.get("url"))
    d = rec.get("doi") or ""
    ax = arxiv_id(rec.get("url"), d)
    t = norm_title(rec.get("title", ""))
    for c in cases:
        if u and u in c["urls"]:
            return c["id"]
        if d and d in c["dois"]:
            return c["id"]
        if ax and ax in c["arxiv"]:
            return c["id"]
        for ct in c["titles"]:
            nct = norm_title(ct)
            if len(nct) > 25 and (nct in t or t in nct or difflib.SequenceMatcher(None, t, nct).ratio() >= 0.85):
                return c["id"]
    return None


# ---------------------------------------------------------------- 粗筛
def rule_screen(rec: dict) -> tuple[bool, str]:
    title = rec.get("title") or ""
    text = title + " " + (rec.get("abstract") or "")
    if not title:
        return False, "无标题"
    if rec.get("is_retracted") or RETRACT_RE.search(title):
        return False, "撤稿"
    if (rec.get("venue_quality") or {}).get("venue_tier") == "疑似劫持":
        return False, "疑似劫持期刊"
    if (rec.get("work_type") or "") in ("review", "dataset", "software", "peer-review", "erratum", "retraction",
                                        "editorial", "study-registration", "supplementary-materials", "book-review"):
        return False, f"类型排除:{rec.get('work_type')}"
    if REVIEW_RE.search(title):
        return False, "综述/系统评价"
    if BENCH_RE.search(title) and not SCENE_RE.search(title):
        return False, "纯模型测评/数据集"
    if not TECH_RE.search(text):
        return False, "未命中技术词"
    if not SCENE_RE.search(text):
        return False, "未命中场景词"
    return True, "通过"


def relevance(rec: dict) -> float:
    title = rec.get("title") or ""
    text = title + " " + (rec.get("abstract") or "")
    s = 0.0
    s += 2.0 * len(set(m.group(0).lower() for m in EVID_RE.finditer(text)))
    s += 1.5 * len(set(m.group(0).lower() for m in NEG_RE.finditer(text)))
    s += 1.0 * rec.get("priority", 1)
    if TECH_RE.search(title):
        s += 2
    if SCENE_RE.search(title):
        s += 2
    for k, rx in GAP_HINTS.items():
        if rx.search(text) or (k == "japan_korea" and set(rec.get("countries") or []) & {"JP", "KR"}) \
                or (k == "latin_america" and set(rec.get("countries") or []) & {"BR", "MX", "CO", "CL", "AR", "PE"}) \
                or (k == "china" and set(rec.get("countries") or []) & {"CN", "HK", "TW", "MO"}) \
                or (k == "global_south" and set(rec.get("countries") or []) & {"NG", "KE", "IN", "ID", "PK", "GH", "BD", "PH", "VN"}):
            s += 1.0
            rec.setdefault("gap_hints", []).append(k)
    if rec.get("layer") in ("L2", "L3"):
        s += 2.0  # 机构博客/教学中心的实践文章数量少，适当加权
    if not rec.get("abstract"):
        s -= 1.0
    return round(s, 2)


def dedup(records: list[dict], log) -> tuple[list[dict], int]:
    kept: list[dict] = []
    by_key: dict[str, dict] = {}
    titles: list[tuple[str, dict]] = []
    dup = 0
    for r in records:
        keys = []
        if r.get("doi"):
            keys.append("doi:" + r["doi"])
        ax = arxiv_id(r.get("url"), r.get("doi"))
        if ax:
            keys.append("arxiv:" + ax)
        if r.get("url"):
            keys.append("url:" + norm_url(r["url"]))
        hit = next((by_key[k] for k in keys if k in by_key), None)
        t = norm_title(r.get("title", ""))
        if hit is None and t:
            tw = set(t.split())
            for kt, kw, kr in titles:
                if kt == t:
                    hit = kr
                    break
                if len(t) > 30 and tw and kw:
                    inter = len(tw & kw)
                    if inter / len(tw | kw) < 0.6:
                        continue  # 词集合差异大，跳过昂贵的相似度计算
                    if difflib.SequenceMatcher(None, t, kt).ratio() >= 0.9:
                        hit = kr
                        break
        if hit is not None:
            dup += 1
            hit.setdefault("also_seen_in", [])
            if r["source_id"] not in hit["also_seen_in"] and r["source_id"] != hit["source_id"]:
                hit["also_seen_in"].append(r["source_id"])
            if len(r.get("abstract") or "") > len(hit.get("abstract") or ""):
                hit["abstract"] = r["abstract"]
            for fld in ("countries", "institutions", "venue", "doi", "venue_quality"):
                if not hit.get(fld) and r.get(fld):
                    hit[fld] = r[fld]
            for k in keys:
                by_key.setdefault(k, hit)
            continue
        kept.append(r)
        for k in keys:
            by_key[k] = r
        titles.append((t, set(t.split()), r))
    return kept, dup


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--days", type=int, default=30, help="回溯近 N 天（默认 30）")
    ap.add_argument("--only", help="只跑指定信源 id，逗号分隔")
    ap.add_argument("--timeout", type=int, default=30, help="单个请求超时秒数")
    ap.add_argument("--out", help="输出 JSONL 路径（默认 candidates/raw/今天日期.jsonl）")
    ap.add_argument("--log", help="日志路径（默认 candidates/logs/fetch-时间戳.log）")
    ap.add_argument("--date", help="输出文件日期标签（默认今天）")
    args = ap.parse_args()

    today = dt.date.today()
    since = today - dt.timedelta(days=args.days)
    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    log_path = Path(args.log) if args.log else LOG_DIR / f"fetch-{stamp}.log"
    logf = open(log_path, "a", encoding="utf-8")

    def log(msg: str):
        logf.write(f"{dt.datetime.now():%H:%M:%S} {msg}\n")
        logf.flush()

    cfg = json.loads(FEEDS.read_text(encoding="utf-8"))
    only = set(args.only.split(",")) if args.only else None
    fx = Fetcher(cfg.get("user_agent", "ai-teaching-cases-intake"), args.timeout, log)
    log(f"开始抓取：近 {args.days} 天（{since} 起）")

    all_recs, status = [], {}
    for src in cfg["sources"]:
        if not src.get("enabled", True) or (only and src["id"] not in only):
            continue
        t0 = time.time()
        try:
            recs = HANDLERS[src["kind"]](src, fx, since, log)
            for r in recs:
                r.update({"source_id": src["id"], "source_name": src["name"], "layer": src["layer"]})
            all_recs.extend(recs)
            status[src["id"]] = {"ok": True, "n": len(recs), "secs": round(time.time() - t0, 1)}
            log(f"[{src['id']}] 成功：{len(recs)} 条，{time.time()-t0:.1f}s")
        except Exception as e:
            status[src["id"]] = {"ok": False, "error": str(e)[:200], "n": 0, "secs": round(time.time() - t0, 1)}
            log(f"[{src['id']}] 失败：{e}")

    fetched = len(all_recs)
    passed, reasons = [], {}
    for r in all_recs:
        ok, why = rule_screen(r)
        if ok:
            passed.append(r)
        else:
            reasons[why] = reasons.get(why, 0) + 1
    deduped, ndup = dedup(passed, log)
    cases = load_existing_cases()
    final, existing = [], []
    for r in deduped:
        cid = matches_existing(r, cases)
        if cid:
            existing.append((cid, r.get("title")))
            continue
        r["rule_score"] = relevance(r)
        r["candidate_id"] = "C" + hashlib.sha1((r.get("doi") or norm_url(r.get("url")) or r["title"]).encode()).hexdigest()[:10]
        r["discovered"] = today.isoformat()
        final.append(r)
    final.sort(key=lambda r: -r["rule_score"])

    out_path = Path(args.out) if args.out else RAW_DIR / f"{args.date or today.isoformat()}.jsonl"
    with open(out_path, "w", encoding="utf-8") as f:
        for r in final:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    ok_src = [k for k, v in status.items() if v["ok"]]
    bad_src = [k for k, v in status.items() if not v["ok"]]
    summary = {"days": args.days, "since": since.isoformat(), "fetched": fetched, "rule_passed": len(passed),
               "rule_rejected": reasons, "duplicates_removed": ndup, "existing_cases_removed": existing,
               "candidates": len(final), "sources": status, "output": str(out_path.relative_to(ROOT)) if out_path.is_relative_to(ROOT) else str(out_path)}
    (out_path.with_suffix(".summary.json")).write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    log("汇总：" + json.dumps(summary, ensure_ascii=False))
    logf.close()
    print(f"抓取 {fetched} 条 → 规则粗筛 {len(passed)} → 去重后 {len(deduped)} → 排除已入库 {len(existing)} → 候选 {len(final)}；"
          f"源成功 {len(ok_src)}/{len(status)}" + (f"，失败：{','.join(bad_src)}" if bad_src else "") + f"；输出 {summary['output']}")
    return 0 if ok_src else 1


if __name__ == "__main__":
    sys.exit(main())
