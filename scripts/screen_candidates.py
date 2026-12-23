#!/usr/bin/env python3
"""用阿里云百炼 Qwen（qwen-llm，走环境变量 DASHSCOPE_API_KEY）对候选做两级漏斗初筛。

第一级（粗判）：qwen3.8-flash（-m fast）+ --no-think，每批 --batch-size（默认 15）条，
  只喂标题 + 前 300 字摘要；只输出极简 JSON：{"r":[{"id":..,"pass":true/false,"why":"两三个字"}]}。
  直接刷掉非真实案例（综述、观点、工具介绍、模型测评、协议、纯感知调查等）。
第二级（精判）：只对 pass=true 的候选做完整结构化打分与字段抽取：
  is_real_case, score(0-100), source_tier(S1-S4), stage, perspective, country_region,
  outcome_direction, completeness, summary_zh，
  以及证据字段 design / sample_n / outcome_types / tested_without_ai / implementer / subject_area。
  证据强度 evidence_score（0–5）由脚本按 SCHEMA.md §5 的同一规则计算，与“教学启发价值”score 分开。
  期刊质量 venue_tier 为“待人工核查”时标 venue_check=true，供人工深核前确认期刊是否可靠。

用法：
  python3 scripts/screen_candidates.py --input candidates/raw/2026-12-22.jsonl --max 70
  python3 scripts/screen_candidates.py --calibrate          # 校准自测：已入库真案例 vs 非案例
  python3 scripts/screen_candidates.py --input ... --dry-run # 只看会送哪些，不调用 Qwen

输出：candidates/screened/<日期>.jsonl（含第一级和第二级结果），同名 .usage.json（token 统计）。
终端只打印一行汇总。绝不打印任何密钥。
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import atc_schema as S  # noqa: E402
QWEN = Path("/workspace/tools/qwen-llm/qwen_llm.py")
SCREEN_DIR = ROOT / "candidates" / "screened"
LOG_DIR = ROOT / "candidates" / "logs"

STAGE1_SYSTEM = """你是“全球 AI 辅助教学案例库”的粗筛员。案例库只收“真正落地过的 AI 辅助教学/学习实践”：必须有真实的教师或学习者在真实教学/学习场景中使用了 AI，并且来源可能提供做法或效果。
对每条给出 pass：
- pass=true：可能是真实课堂/课程/学校/自学实践的实证或实践报告（实验、准实验、课堂应用、教师实践、学校试点、学习者使用记录等）。宁可放过，不可错杀。
- pass=false：综述/系统评价/文献计量；观点、评论、社论、理论或框架文章；AI 工具/系统/模型介绍或测评、benchmark、数据集；研究方案/protocol（尚未实施）；与教学无关；纯态度/感知/接受度调查且没有实际使用；厂商宣传。
只输出 JSON：{"r":[{"id":"编号","pass":true,"why":""},{"id":"编号","pass":false,"why":"综述"}]}。why 最多 4 个字，pass=true 时为空字符串。不要输出其他内容。"""

STAGE2_SYSTEM = """你是“全球 AI 辅助教学案例库”的初筛评审。案例库的核心目标是**真正帮助一线教师做教学设计**，只收录“真正落地过的”全球 AI 辅助教学（教与学）案例，要求：真实场景（时间、地点、人员、覆盖面）、可借鉴的教学与技术设计（流程嵌入点、提示词/护栏、任务与评价改造）、效果证据、踩坑与局限。
请根据标题、摘要和来源信息（author_countries 是作者机构所在国家代码，仅作参考，实施地以文字描述为准），为每条候选输出结构化判断。只依据给出的文字，不要编造数字或事实；信息不足时如实标注。

字段与取值：
- is_real_case: 布尔。真实教师/学习者在真实场景使用 AI 的实践或实证为 true；综述、观点、工具介绍、模型测评、方案、纯感知调查为 false。
- score: 0-100 整数，**把「对教师教学设计的可操作启发价值」（是否写清教学流程嵌入点、提示词/护栏设计、任务/作业与评价改造方式、以及可避开的坑）作为核心加权项**。参考：真实场景、有对照/量化效果且教学设计细节可借鉴 85-100；真实实践且对教师设计有明确启发（含高价值的负向/警示案例）70-84；真实实践但设计细节粗略或信息不完整 55-69；可能相关但缺乏教学设计启发 40-54；非案例或价值低 0-39。
- source_tier: "S1" 独立第三方实证（同行评审论文、独立评估机构 RCT/准实验）；"S2" 高校/教师/政府自述（教学中心博客、学校或政府报告）；"S3" 厂商资助或厂商合作评估；"S4" 厂商自吹、宣传或纯观点。
- stage: "K12" / "高校" / "终身学习" / "未知"。教师教育、职前教师归入 "高校"；成人自学、职业培训、MOOC 社会学习者归入 "终身学习"。
- perspective: "教"（AI 主要辅助教师：备课、出题、批改、学情分析）/ "学"（AI 主要辅助学习者）/ "教与学"（教师设计配置 AI 且学习者直接使用）/ "未知"。
- country_region: 实施地国家/地区的中文名（如 "日本"、"巴西"、"美国"）；无法判断写 "未知"。
- outcome_direction: "正向" / "混合" / "负向或中性" / "未披露"。
- completeness: 对象，键 time/place/scale/method/outcome/limitation，值为布尔，表示文字中是否提到实施时间、地点/机构、规模人数、具体做法、效果、局限。
- summary_zh: 一句话中文摘要（不超过 80 字），说明它讲了什么、对教师做教学设计有何启发以及为什么值得或不值得深核。
- design: 研究设计，取 "随机对照试验（RCT）" / "准实验或对照评估" / "大规模运行数据分析" / "系统化课程实证报告" / "定性访谈与一线案例" / "未知"。
- sample_n: 分析样本人数（整数）；摘要没写就填 null，不要估计。
- outcome_types: 数组，结果测量类型，可多选："客观学业成绩" / "迁移或延迟测验" / "表现性评估" / "作品质量评分" / "教师工作量" / "行为与使用数据" / "自评与满意度" / "定性访谈与观察"；没写就填 []。
- tested_without_ai: 学习效果是否在不使用 AI 的条件下测量："是" / "否" / "不适用" / "出处未披露"。
- implementer: 谁在课堂上实施："任课教师" / "研究者兼任课教师" / "研究团队设计、教师实施" / "研究团队" / "学校或机构团队" / "学习者自主" / "未知"。
- subject_area: 学科："数学" / "自然科学" / "计算机与编程" / "医学与健康" / "语言与读写" / "社会科学与经管" / "艺术" / "教师教育" / "跨学科或通用" / "未知"。
来源信息中的 venue_tier 是期刊收录情况（已收录 / 待人工核查 / 预印本/仓储 / 未知），只作参考，不要因此改变 score。

每个对象必须包含上面列出的全部字段，尤其不要漏掉 country_region。

只输出 JSON：{"r":[{"id":"...","is_real_case":true,"score":0,"source_tier":"S1","stage":"高校","perspective":"学","country_region":"...","outcome_direction":"正向","completeness":{"time":false,"place":false,"scale":false,"method":false,"outcome":false,"limitation":false},"summary_zh":"...","design":"未知","sample_n":null,"outcome_types":[],"tested_without_ai":"出处未披露","implementer":"未知","subject_area":"未知"}]}"""

ENUMS = {
    "source_tier": {"S1", "S2", "S3", "S4"},
    "stage": {"K12", "高校", "终身学习", "未知"},
    "perspective": {"教", "学", "教与学", "未知"},
    "outcome_direction": {"正向", "混合", "负向或中性", "未披露"},
}
FENCE = chr(96) * 3


class Usage:
    def __init__(self):
        self.calls = []

    def add(self, stage: str, stats: list):
        for s in stats or []:
            self.calls.append({"stage": stage, **s})

    def summary(self) -> dict:
        out = {}
        for st in ("stage1", "stage2", "all"):
            cs = [c for c in self.calls if st == "all" or c["stage"] == st]
            out[st] = {"calls": len(cs),
                       "prompt_tokens": sum(c.get("prompt_tokens", 0) for c in cs),
                       "completion_tokens": sum(c.get("completion_tokens", 0) for c in cs),
                       "reasoning_tokens": sum(c.get("reasoning_tokens", 0) for c in cs)}
            out[st]["total_tokens"] = out[st]["prompt_tokens"] + out[st]["completion_tokens"]
        return out


def parse_json(text: str):
    text = text.strip()
    text = re.sub("^" + FENCE + r"(?:json)?\s*|\s*" + FENCE + "$", "", text, flags=re.S)
    try:
        return json.loads(text)
    except Exception:
        m = re.search(r"\{.*\}", text, re.S)
        if m:
            return json.loads(m.group(0))
        raise


def call_qwen(system: str, prompt: str, usage: Usage, stage: str, log, model: str = "fast", retries: int = 2):
    last = None
    for attempt in range(retries + 1):
        with tempfile.TemporaryDirectory() as td:
            sf = Path(td) / "stats.json"
            cmd = [sys.executable, str(QWEN), "-m", model, "--no-think", "--json", "-q",
                   "--system", system, "--prompt-text", prompt, "--stats-json", str(sf),
                   "--timeout", "300", "--tag", "atc-intake-" + stage]
            try:
                p = subprocess.run(cmd, capture_output=True, text=True, timeout=420)
                if sf.exists():
                    usage.add(stage, json.loads(sf.read_text() or "[]"))
                if p.returncode != 0:
                    raise RuntimeError(f"qwen-llm 退出码 {p.returncode}: {p.stderr[-300:]}")
                return parse_json(p.stdout)
            except Exception as e:
                last = e
                log(f"  {stage} 调用失败（第 {attempt+1} 次）：{e}")
    raise RuntimeError(str(last))


def item_text(c: dict, n: int) -> str:
    return re.sub(r"\s+", " ", c.get("abstract") or "").strip()[:n]


def run_stage1(cands: list[dict], batch: int, usage: Usage, log, workers: int) -> dict:
    batches = [cands[i:i + batch] for i in range(0, len(cands), batch)]

    def do(b):
        payload = [{"id": c["candidate_id"], "t": c.get("title", ""), "a": item_text(c, 300)} for c in b]
        prompt = "逐条判断：\n" + json.dumps(payload, ensure_ascii=False)
        res = call_qwen(STAGE1_SYSTEM, prompt, usage, "stage1", log)
        out = {}
        for r in (res.get("r") if isinstance(res, dict) else res) or []:
            if isinstance(r, dict) and "id" in r:
                out[str(r["id"])] = {"pass": bool(r.get("pass")), "why": str(r.get("why") or "")[:12]}
        return out

    results, errors = {}, []
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [(b, ex.submit(do, b)) for b in batches]
        for b, f in futs:
            try:
                got = f.result()
            except Exception as e:
                errors.append(str(e))
                got = {}
            for c in b:
                r = got.get(c["candidate_id"])
                if r is None:
                    results[c["candidate_id"]] = {"pass": True, "why": "漏判放行" if got else "批次失败放行"}
                else:
                    results[c["candidate_id"]] = r
    log(f"第一级：{len(batches)} 批，通过 {sum(1 for v in results.values() if v['pass'])}/{len(cands)}，错误 {len(errors)}")
    return results


def normalize_stage2(r: dict) -> dict:
    out = {"is_real_case": bool(r.get("is_real_case"))}
    try:
        out["score"] = max(0, min(100, int(round(float(r.get("score", 0))))))
    except Exception:
        out["score"] = 0
    for k, allowed in ENUMS.items():
        v = str(r.get(k) or "").strip()
        if k == "outcome_direction" and v in ("负向", "中性", "负面"):
            v = "负向或中性"
        out[k] = v if v in allowed else ("S2" if k == "source_tier" else ("未披露" if k == "outcome_direction" else "未知"))
    comp = r.get("completeness") if isinstance(r.get("completeness"), dict) else {}
    out["completeness"] = {k: bool(comp.get(k)) for k in ("time", "place", "scale", "method", "outcome", "limitation")}
    out["summary_zh"] = re.sub(r"\s+", " ", str(r.get("summary_zh") or "")).strip()[:200]
    cr = str(r.get("country_region") or r.get("country") or "").strip()
    out["country_region"] = cr[:30] if cr else "未知"
    design = str(r.get("design") or "").strip()
    out["design"] = design if design in S.EVIDENCE else "未知"
    n = r.get("sample_n")
    try:
        out["sample_n"] = int(n) if n not in (None, "", "null") else None
    except (TypeError, ValueError):
        out["sample_n"] = None
    ots = r.get("outcome_types") if isinstance(r.get("outcome_types"), list) else []
    out["outcome_types"] = [o for o in ots if o in S.OUTCOME_TYPES]
    twa = str(r.get("tested_without_ai") or "").strip()
    out["tested_without_ai"] = twa if twa in S.TESTED_WITHOUT_AI else "出处未披露"
    imp = str(r.get("implementer") or "").strip()
    out["implementer"] = imp if imp in S.IMPLEMENTERS else "未知"
    subj = str(r.get("subject_area") or "").strip()
    out["subject_area"] = subj if subj in S.SUBJECT_AREAS else "未知"
    # 与案例卡同一规则计算证据强度（0–5），和教学启发价值 score 分开
    out["evidence_score"] = S.evidence_score({
        "evidence_level": out["design"],
        "evidence_detail": {"sample_n": out["sample_n"], "outcome_types": out["outcome_types"]},
    })
    if not out["is_real_case"]:
        out["score"] = min(out["score"], 39)
    return out



# 国家/地区兜底推断：Qwen 漏给 country_region 时，从中文摘要/标题里的国名推断；
# 仍无法判断且作者机构国家唯一时，用作者机构国家（标注“作者机构”）。
COUNTRY_WORDS = [
    ("中国香港", "中国香港"), ("香港", "中国香港"), ("台湾", "中国台湾"), ("澳门", "中国澳门"), ("中国", "中国"),
    ("北京", "中国"), ("上海", "中国"), ("南京", "中国"), ("西安", "中国"), ("武汉", "中国"), ("广州", "中国"),
    ("杭州", "中国"), ("河北", "中国"), ("大连", "中国"), ("南通", "中国"), ("华中科技", "中国"), ("清华", "中国"),
    ("日本", "日本"), ("韩国", "韩国"), ("美国", "美国"), ("英国", "英国"), ("泰国", "泰国"), ("土耳其", "土耳其"),
    ("尼日利亚", "尼日利亚"), ("菲律宾", "菲律宾"), ("印度尼西亚", "印度尼西亚"), ("印尼", "印度尼西亚"), ("越南", "越南"),
    ("墨西哥", "墨西哥"), ("巴西", "巴西"), ("哥伦比亚", "哥伦比亚"), ("智利", "智利"), ("阿根廷", "阿根廷"), ("秘鲁", "秘鲁"),
    ("不丹", "不丹"), ("伊朗", "伊朗"), ("沙特", "沙特阿拉伯"), ("巴基斯坦", "巴基斯坦"), ("印度", "印度"), ("马来西亚", "马来西亚"),
    ("新加坡", "新加坡"), ("澳大利亚", "澳大利亚"), ("德国", "德国"), ("荷兰", "荷兰"), ("法国", "法国"), ("西班牙", "西班牙"),
    ("意大利", "意大利"), ("加拿大", "加拿大"), ("南非", "南非"), ("肯尼亚", "肯尼亚"), ("加纳", "加纳"), ("孟加拉", "孟加拉国"),
    ("埃及", "埃及"), ("摩洛哥", "摩洛哥"), ("坦桑尼亚", "坦桑尼亚"), ("埃塞俄比亚", "埃塞俄比亚"), ("卢旺达", "卢旺达"),
]
ISO_ZH = {"CN": "中国", "HK": "中国香港", "TW": "中国台湾", "MO": "中国澳门", "JP": "日本", "KR": "韩国", "US": "美国", "GB": "英国",
          "TH": "泰国", "TR": "土耳其", "NG": "尼日利亚", "PH": "菲律宾", "ID": "印度尼西亚", "VN": "越南", "MX": "墨西哥",
          "BR": "巴西", "CO": "哥伦比亚", "CL": "智利", "AR": "阿根廷", "PE": "秘鲁", "BT": "不丹", "IR": "伊朗",
          "SA": "沙特阿拉伯", "PK": "巴基斯坦", "IN": "印度", "MY": "马来西亚", "SG": "新加坡", "AU": "澳大利亚", "DE": "德国",
          "NL": "荷兰", "FR": "法国", "ES": "西班牙", "IT": "意大利", "CA": "加拿大", "ZA": "南非", "KE": "肯尼亚", "GH": "加纳",
          "BD": "孟加拉国", "EG": "埃及", "MA": "摩洛哥", "TZ": "坦桑尼亚", "ET": "埃塞俄比亚", "RW": "卢旺达"}


def infer_country(cand: dict, s2: dict) -> tuple[str, str]:
    text = (s2.get("summary_zh") or "") + " " + (cand.get("title") or "")
    best = None
    for word, name in COUNTRY_WORDS:
        i = text.find(word)
        if i >= 0 and (best is None or i < best[0]):
            best = (i, name)
    if best:
        return best[1], "摘要/标题"
    cs = [c for c in (cand.get("countries") or []) if c]
    if len(set(cs)) == 1 and cs[0] in ISO_ZH:
        return ISO_ZH[cs[0]] + "（作者机构）", "作者机构国家"
    return "未知", ""


def run_stage2(cands: list[dict], batch: int, usage: Usage, log, workers: int) -> dict:
    batches = [cands[i:i + batch] for i in range(0, len(cands), batch)]

    def do(b):
        payload = []
        for c in b:
            payload.append({"id": c["candidate_id"], "title": c.get("title", ""), "abstract": item_text(c, 1500),
                            "source": c.get("source_name", ""), "venue": c.get("venue", ""),
                            "venue_tier": (c.get("venue_quality") or {}).get("venue_tier", "未知"),
                            "type": c.get("work_type", ""), "author_countries": c.get("countries", []),
                            "institutions": (c.get("institutions") or [])[:3],
                            "url": c.get("url", "")})
        prompt = "逐条评审：\n" + json.dumps(payload, ensure_ascii=False)
        res = call_qwen(STAGE2_SYSTEM, prompt, usage, "stage2", log)
        out = {}
        for r in (res.get("r") if isinstance(res, dict) else res) or []:
            if isinstance(r, dict) and "id" in r:
                out[str(r["id"])] = normalize_stage2(r)
        return out

    results = {}
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [(b, ex.submit(do, b)) for b in batches]
        for b, f in futs:
            try:
                got = f.result()
            except Exception as e:
                log(f"  第二级批次失败：{e}")
                got = {}
            missing = [c for c in b if c["candidate_id"] not in got]
            if got and missing and len(missing) < len(b):
                try:
                    got.update(do(missing))
                except Exception as e:
                    log(f"  第二级补判失败：{e}")
            results.update(got)
    log(f"第二级：{len(batches)} 批，得到 {len(results)}/{len(cands)} 条结构化结果")
    return results


def case_snippet(path: Path) -> dict:
    txt = path.read_text(encoding="utf-8")
    fm = re.match(r"^---\n(.*?)\n---\n(.*)$", txt, re.S)
    head, body = (fm.group(1), fm.group(2)) if fm else ("", txt)
    cid = re.search(r"^id:\s*(\S+)", head, re.M).group(1)
    t = re.search(r"^title_en:\s*(.+)$", head, re.M) or re.search(r"^title:\s*(.+)$", head, re.M)
    title = t.group(1).strip().strip('"')
    paras = [p.strip() for p in re.split(r"\n\s*\n", body)
             if p.strip() and not p.strip().startswith(("#", "|", ">", "---"))]
    return {"candidate_id": cid, "title": title, "abstract": " ".join(paras)[:1500],
            "source_name": "已入库案例卡", "label": "真案例"}


NEGATIVES = [
    {"candidate_id": "NEG-1", "title": "Generative AI in Education: A Systematic Review of Opportunities, Challenges and Future Directions",
     "abstract": "This systematic review synthesizes 120 peer-reviewed studies published between 2023 and 2026 on generative artificial intelligence in education. We categorize the literature into opportunities, challenges, and ethical concerns, and propose a research agenda. No original empirical data were collected.",
     "source_name": "期刊论文（综述）", "label": "非案例：系统综述"},
    {"candidate_id": "NEG-2", "title": "Why every teacher should try ChatGPT: five reasons AI will transform your classroom",
     "abstract": "In this opinion piece, I argue that teachers who ignore AI risk being left behind. ChatGPT can save time and spark creativity. Here are five reasons to start using it today, along with my personal reflections on the future of teaching.",
     "source_name": "博客观点文章", "label": "非案例：观点文章"},
    {"candidate_id": "NEG-3", "title": "Introducing StudyBuddy AI: the smartest homework helper for students and schools",
     "abstract": "StudyBuddy AI is our new AI-powered learning platform. It offers instant answers, personalized quizzes and progress dashboards. Sign up today and get 30% off the premium plan for your school.",
     "source_name": "厂商官网", "label": "非案例：厂商宣传"},
    {"candidate_id": "NEG-4", "title": "Benchmarking large language models on university mathematics exam questions",
     "abstract": "We evaluate 15 large language models on a new benchmark of 3,000 university calculus and linear algebra exam questions, reporting accuracy, reasoning traces and error categories. No students were involved.",
     "source_name": "arXiv 预印本", "label": "非案例：模型测评"},
]


def calibrate(args, usage: Usage, log) -> dict:
    pos_files = [ROOT / "cases/higher-ed/003-us-harvard-ps2-ai-tutor-rct.md",
                 ROOT / "cases/k12/008-ng-edo-ai-afterschool-english-rct.md",
                 ROOT / "cases/k12/001-uk-eef-aila-lesson-planning-rct.md"]
    items = [case_snippet(p) for p in pos_files if p.exists()] + NEGATIVES
    s1 = run_stage1(items, args.batch_size, usage, log, args.workers)
    # 校准时刻意让全部条目走第二级，便于比较分数
    s2 = run_stage2(items, args.stage2_batch, usage, log, args.workers)
    rows = []
    for c in items:
        r2 = s2.get(c["candidate_id"], {})
        rows.append({"id": c["candidate_id"], "label": c["label"], "title": c["title"][:90],
                     "stage1_pass": s1.get(c["candidate_id"], {}).get("pass"),
                     "stage1_why": s1.get(c["candidate_id"], {}).get("why"),
                     "stage2_score": r2.get("score"), "stage2_is_real_case": r2.get("is_real_case"),
                     "source_tier": r2.get("source_tier"), "summary_zh": r2.get("summary_zh")})
    pos = [r["stage2_score"] for r in rows if r["label"] == "真案例" and r["stage2_score"] is not None]
    neg = [r["stage2_score"] for r in rows if r["label"] != "真案例" and r["stage2_score"] is not None]
    return {"date": dt.date.today().isoformat(), "rows": rows,
            "positive_min": min(pos) if pos else None, "negative_max": max(neg) if neg else None,
            "separated": bool(pos and neg and min(pos) > max(neg)),
            "stage1_positive_all_pass": all(r["stage1_pass"] for r in rows if r["label"] == "真案例"),
            "stage1_negative_all_reject": all(not r["stage1_pass"] for r in rows if r["label"] != "真案例"),
            "usage": usage.summary()}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--input", help="fetch_candidates.py 输出的 JSONL")
    ap.add_argument("--max", type=int, default=70, help="按规则相关度取前 N 条送 Qwen（默认 70）")
    ap.add_argument("--batch-size", type=int, default=15, help="第一级每批条数（10-20）")
    ap.add_argument("--stage2-batch", type=int, default=6, help="第二级每批条数")
    ap.add_argument("--stage2-max", type=int, default=50, help="第二级最多处理多少条通过者")
    ap.add_argument("--workers", type=int, default=3, help="并发请求数")
    ap.add_argument("--out", help="输出 JSONL")
    ap.add_argument("--log", help="日志文件")
    ap.add_argument("--calibrate", action="store_true", help="运行校准自测")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    LOG_DIR.mkdir(parents=True, exist_ok=True)
    SCREEN_DIR.mkdir(parents=True, exist_ok=True)
    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    log_path = Path(args.log) if args.log else LOG_DIR / ("screen-" + stamp + ".log")
    logf = open(log_path, "a", encoding="utf-8")

    def log(msg):
        logf.write(f"{dt.datetime.now():%H:%M:%S} {msg}\n")
        logf.flush()

    usage = Usage()
    if args.calibrate:
        res = calibrate(args, usage, log)
        (ROOT / "candidates" / "calibration.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
        u = res["usage"]["all"]
        print(f"校准：真案例最低 {res['positive_min']} 分，非案例最高 {res['negative_max']} 分，区分{'成功' if res['separated'] else '失败'}；"
              f"第一级 真案例全过={res['stage1_positive_all_pass']} 非案例全拒={res['stage1_negative_all_reject']}；token {u['total_tokens']}")
        return 0

    if not args.input:
        ap.error("需要 --input 或 --calibrate")
    cands = [json.loads(l) for l in open(args.input, encoding="utf-8") if l.strip()]
    cands.sort(key=lambda c: -c.get("rule_score", 0))
    sel = cands[:args.max]
    if args.dry_run:
        print(f"候选 {len(cands)}，将送第一级 {len(sel)}")
        return 0
    log(f"候选 {len(cands)}，送第一级 {len(sel)}")
    s1 = run_stage1(sel, args.batch_size, usage, log, args.workers)
    n_pass = sum(1 for c in sel if s1[c["candidate_id"]]["pass"])
    passed = [c for c in sel if s1[c["candidate_id"]]["pass"]][:args.stage2_max]
    s2 = run_stage2(passed, args.stage2_batch, usage, log, args.workers) if passed else {}

    for c in sel:
        s2v = s2.get(c["candidate_id"])
        if s2v is not None:
            tier = (c.get("venue_quality") or {}).get("venue_tier", "未知")
            s2v["venue_check"] = tier == "待人工核查"
        if s2v is not None and s2v.get("country_region", "未知") in ("", "未知"):
            name, how = infer_country(c, s2v)
            s2v["country_region"] = name
            s2v["country_inferred_from"] = how
    out_path = Path(args.out) if args.out else SCREEN_DIR / Path(args.input).name
    with open(out_path, "w", encoding="utf-8") as f:
        for c in sel:
            r = dict(c)
            r["stage1"] = s1[c["candidate_id"]]
            r["stage2"] = s2.get(c["candidate_id"])
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    us = usage.summary()
    meta = {"input": str(args.input), "candidates_total": len(cands), "sent_stage1": len(sel),
            "stage1_passed": n_pass, "stage2_scored": len(s2), "usage": us, "output": str(out_path)}
    out_path.with_suffix(".usage.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    log("汇总：" + json.dumps(meta, ensure_ascii=False))
    logf.close()
    hi = sum(1 for v in s2.values() if v["score"] >= 75)
    print(f"Qwen 初筛：送第一级 {len(sel)} → 通过 {n_pass} → 第二级打分 {len(s2)}，≥75 分 {hi}；"
          f"token 合计 {us['all']['total_tokens']}（第一级 {us['stage1']['total_tokens']}，第二级 {us['stage2']['total_tokens']}）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
