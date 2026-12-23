"""案例卡 v3 规范的共享定义：枚举、正文小节、证据强度评分、加载函数。

validate_cases.py、export_index.py、export_data.py、build_site.py 都从这里取定义，避免多处维护。
只依赖 Python 3 与 PyYAML。
"""
from __future__ import annotations

import datetime as dt
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CASES_DIR = ROOT / "cases"
PATTERNS_DIR = ROOT / "patterns"
SCHEMA_VERSION = 3

STAGES = [("K12", "k12"), ("高校", "higher-ed"), ("终身学习", "lifelong")]
STAGE_DIRS = {d: s for s, d in STAGES}
PERSPECTIVES = ["教", "学", "教与学"]
AI_ROLES = [
    "苏格拉底式导师", "反馈与批改助手", "备课与教学设计助手", "助教与答疑分流",
    "情景模拟与角色扮演", "个性化练习与自学伴侣", "课堂协作与探究脚手架",
]
DEPLOY = ["机构自建或定制系统", "政府或学校平台内置", "通用大模型+教师设计工作流", "商业教育产品试点"]
EVIDENCE = [
    "随机对照试验（RCT）", "准实验或对照评估", "大规模运行数据分析",
    "系统化课程实证报告", "定性访谈与一线案例",
]
REUSABILITY = ["高", "中", "低"]
STATUS = ["已收录", "待复核", "已更新"]

# ---- v3 新增 ----
SUBJECT_AREAS = ["数学", "自然科学", "计算机与编程", "医学与健康", "语言与读写", "社会科学与经管", "艺术", "教师教育", "跨学科或通用"]
MODEL_ERAS = ["早期聊天模型（2022–2023，如 GPT-3.5）", "GPT-4 级模型（2023–2024）", "推理与多模态模型（2025 起）", "出处未披露"]
IMPLEMENTERS = ["任课教师", "研究者兼任课教师", "研究团队设计、教师实施", "研究团队", "学校或机构团队", "学习者自主"]
OUTCOME_TYPES = ["客观学业成绩", "迁移或延迟测验", "表现性评估", "作品质量评分", "教师工作量", "行为与使用数据", "自评与满意度", "定性访谈与观察"]
OBJECTIVE_OUTCOMES = {"客观学业成绩", "迁移或延迟测验", "表现性评估", "作品质量评分"}
TESTED_WITHOUT_AI = ["是", "否", "不适用", "出处未披露"]
YES_NO = ["是", "否"]
COST_ACCESS = ["免费工具即可复现", "需付费订阅或商业产品", "需机构平台或定制开发", "出处未披露"]
RESOURCE_LEVELS = ["低", "中", "高"]
CLASS_SIZES = ["小班（≤30 人）", "常规班（31–60 人）", "大班或大规模（>60 人）", "大规模开放课程", "个人自学", "教师个人使用", "出处未披露"]
TEACHER_PREP = ["低", "中", "高"]
FOLLOWUP_STATUS = ["未回访", "仍在使用", "已扩展", "已停止", "无法确认"]
FOLLOWUP_DAYS = 365

# UNESCO AI Competency Framework for Teachers（Miao & Cukurova, 2024, doi:10.54675/ZJTE2084）Table 1：
# 5 个方面 × 3 个层级（Acquire / Deepen / Create），编号为“方面.层级”。
UNESCO_CFT = {
    "1.1 Human agency": ("以人为本的思维", "习得"),
    "1.2 Human accountability": ("以人为本的思维", "深化"),
    "1.3 Social responsibility": ("以人为本的思维", "创造"),
    "2.1 Ethical principles": ("AI 伦理", "习得"),
    "2.2 Safe and responsible use": ("AI 伦理", "深化"),
    "2.3 Co-creating ethical rules": ("AI 伦理", "创造"),
    "3.1 Basic AI techniques and applications": ("AI 基础与应用", "习得"),
    "3.2 Application skills": ("AI 基础与应用", "深化"),
    "3.3 Creating with AI": ("AI 基础与应用", "创造"),
    "4.1 AI-assisted teaching": ("AI 教学法", "习得"),
    "4.2 AI–pedagogy integration": ("AI 教学法", "深化"),
    "4.3 AI-enhanced pedagogical transformation": ("AI 教学法", "创造"),
    "5.1 AI enabling lifelong professional learning": ("AI 促进专业发展", "习得"),
    "5.2 AI to enhance organizational learning": ("AI 促进专业发展", "深化"),
    "5.3 AI to support professional transformation": ("AI 促进专业发展", "创造"),
}

SECTIONS = [
    "教师速读卡",
    "Teacher Quick Card",
    "基本档案（时间、地点、人员与覆盖面）",
    "教学背景与核心痛点",
    "教学与技术设计（如何设计）",
    "实际使用方式（如何用 AI）",
    "实证效果与关键数据（达到了什么效果）",
    "意义、价值与可迁移性（意义和价值）",
    "踩坑、局限与反思",
    "原始出处与核查记录",
]
QUICK_ZH = ["做了什么", "效果如何", "我可以怎么试", "需要准备", "最大的坑"]
QUICK_EN = ["What they did", "What happened", "Try it yourself", "What you need", "Biggest pitfall"]
MARK_SOURCE, MARK_INFER = "【出处】", "【推论】"
EN_SOURCE, EN_INFER = "[Source]", "[Inference]"
# 关键数字定位里的“定位符”：PDF 页、表、图、附录、具名小节，或明确标注的例外
LOCATOR_RE = re.compile(
    r"(第\s*\d+(\s*[、，,–-]\s*\d+)*\s*页|表\s*[A-Z]?\d+|图\s*[A-Z]?\d+|附录\s*[A-Z0-9]|Table\s*\d+|Figure\s*\d+|"
    r"「[^」]+」(小节|段|部分)?|正文|待人工核对|原文未直接写出|没有量化)"
)
FM_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n(.*)\Z", re.S)

REQUIRED = [
    "id", "title", "title_en", "stage", "perspective", "ai_role", "deployment_mode",
    "evidence_level", "subject", "subject_area", "country_region", "location", "time_window",
    "participants", "scale_coverage", "language", "source_language", "institution_or_role",
    "tools_models", "stage_of_activity", "reusability", "model_era", "evidence_detail",
    "practicality", "unesco_cft", "followup", "verified_date", "source_urls", "tags",
]
LIST_FIELDS = ["tools_models", "stage_of_activity", "source_urls", "tags", "unesco_cft"]
ENUMS = {
    "stage": set(STAGE_DIRS.values()), "perspective": set(PERSPECTIVES), "ai_role": set(AI_ROLES),
    "deployment_mode": set(DEPLOY), "evidence_level": set(EVIDENCE), "reusability": set(REUSABILITY),
    "status": set(STATUS), "subject_area": set(SUBJECT_AREAS), "model_era": set(MODEL_ERAS),
}
EVIDENCE_DETAIL_ENUMS = {"implementer": IMPLEMENTERS, "tested_without_ai": TESTED_WITHOUT_AI, "independent_evaluation": YES_NO}
PRACTICALITY_ENUMS = {"cost_access": COST_ACCESS, "resource_level": RESOURCE_LEVELS, "class_size": CLASS_SIZES, "teacher_prep": TEACHER_PREP}


def split_frontmatter(text: str):
    m = FM_RE.match(text)
    if not m:
        return None, text
    return yaml.safe_load(m.group(1)), m.group(2)


def parse_sections(body: str) -> list[tuple[str, str]]:
    out, current, buf = [], None, []
    for line in body.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            if current is not None:
                out.append((current, "\n".join(buf).strip()))
            current, buf = m.group(1), []
        elif current is not None:
            buf.append(line)
    if current is not None:
        out.append((current, "\n".join(buf).strip()))
    return out


def evidence_score(fm: dict) -> int:
    """编者的证据强度启发式评分（0–5），不是 EEF 等机构的官方评级。

    设计分：RCT 3、准实验或对照评估 2、大规模运行数据分析 1、系统化课程实证报告 1、定性 0；
    +1：有对照的设计（RCT/准实验）且结果包含客观测量（成绩、迁移/延迟测验、表现性评估、作品盲评等）；
    +1：分析样本 ≥ 100；−1：分析样本 < 30；结果限定在 0–5。
    """
    base = {"随机对照试验（RCT）": 3, "准实验或对照评估": 2, "大规模运行数据分析": 1,
            "系统化课程实证报告": 1, "定性访谈与一线案例": 0}.get(fm.get("evidence_level"), 0)
    ed = fm.get("evidence_detail") or {}
    outcomes = set(ed.get("outcome_types") or [])
    score = base
    if base >= 2 and outcomes & OBJECTIVE_OUTCOMES:
        score += 1
    n = ed.get("sample_n")
    if isinstance(n, int):
        if n >= 100:
            score += 1
        elif n < 30:
            score -= 1
    return max(0, min(5, score))


def data_as_of(cases: list, patterns: list | None = None) -> dt.date:
    """数据截至日期：所有案例核查日期、回访日期和模式更新日期中最新的一天。

    生成的索引和数据只依赖这个日期而不依赖“今天”，同一份数据在哪天生成结果都一样，CI 才能检查生成文件是否最新。
    """
    dates = []
    for c in cases:
        for v in (c.get("verified_date"), (c.get("followup") or {}).get("last_checked")):
            if isinstance(v, str):
                try:
                    v = dt.date.fromisoformat(v)
                except ValueError:
                    v = None
            if isinstance(v, dt.date):
                dates.append(v)
    for p in patterns or []:
        v = p.get("updated")
        if isinstance(v, str):
            try:
                v = dt.date.fromisoformat(v)
            except ValueError:
                v = None
        if isinstance(v, dt.date):
            dates.append(v)
    return max(dates) if dates else dt.date(2026, 1, 1)


def followup_due(fm: dict) -> dt.date | None:
    fu = fm.get("followup") or {}
    last = fu.get("last_checked") or fm.get("verified_date")
    if isinstance(last, str):
        try:
            last = dt.date.fromisoformat(last)
        except ValueError:
            return None
    if isinstance(last, dt.datetime):
        last = last.date()
    return last + dt.timedelta(days=FOLLOWUP_DAYS) if isinstance(last, dt.date) else None


def quick_card(body: str, lang: str = "zh") -> dict:
    """从正文里取出速读卡五行，返回 {标签: 文本}。"""
    title = "教师速读卡" if lang == "zh" else "Teacher Quick Card"
    labels = QUICK_ZH if lang == "zh" else QUICK_EN
    sec = dict(parse_sections(body)).get(title, "")
    out = {}
    for lab in labels:
        m = re.search(r"^- \*\*" + re.escape(lab) + r"\*\*(?:\s*\[[A-Za-z]+\])?[：:]\s*(.+)$", sec, re.M)
        if m:
            out[lab] = m.group(1).strip()
    return out


def load_cases() -> list[dict]:
    cases = []
    for p in sorted(CASES_DIR.rglob("*.md")):
        text = p.read_text(encoding="utf-8")
        fm, body = split_frontmatter(text)
        if not isinstance(fm, dict):
            continue
        fm["_path"] = p.relative_to(ROOT).as_posix()
        fm["_body"] = body
        fm["_evidence_score"] = evidence_score(fm)
        cases.append(fm)
    return sorted(cases, key=lambda c: str(c.get("id", "")))


def load_patterns() -> list[dict]:
    pats = []
    if not PATTERNS_DIR.exists():
        return pats
    for p in sorted(PATTERNS_DIR.glob("P*.md")):
        if p.name.endswith(".en.md"):
            continue
        fm, body = split_frontmatter(p.read_text(encoding="utf-8"))
        if isinstance(fm, dict):
            fm["_path"] = p.relative_to(ROOT).as_posix()
            fm["_body"] = body
            pats.append(fm)
    return pats


# ---- 英文显示名（INDEX.en.md、网站英文版、data/cases.json 使用）----
EN = {
    "K12": "K-12", "高校": "Higher education", "终身学习": "Lifelong learning",
    "教": "Teaching", "学": "Learning", "教与学": "Teaching & learning",
    "苏格拉底式导师": "Socratic tutor", "反馈与批改助手": "Feedback & marking assistant",
    "备课与教学设计助手": "Lesson-planning assistant", "助教与答疑分流": "Teaching assistant & Q&A triage",
    "情景模拟与角色扮演": "Simulation & role-play", "个性化练习与自学伴侣": "Personalised practice & study companion",
    "课堂协作与探究脚手架": "Collaboration & inquiry scaffold",
    "机构自建或定制系统": "Custom-built system", "政府或学校平台内置": "Built into a government/school platform",
    "通用大模型+教师设计工作流": "General-purpose model + teacher-designed workflow", "商业教育产品试点": "Commercial product pilot",
    "随机对照试验（RCT）": "Randomised controlled trial", "准实验或对照评估": "Quasi-experiment / controlled evaluation",
    "大规模运行数据分析": "Large-scale usage data", "系统化课程实证报告": "Systematic course report",
    "定性访谈与一线案例": "Qualitative / practitioner account",
    "数学": "Mathematics", "自然科学": "Science", "计算机与编程": "Computing & programming", "医学与健康": "Medicine & health",
    "语言与读写": "Language & literacy", "社会科学与经管": "Social sciences & business", "艺术": "Arts",
    "教师教育": "Teacher education", "跨学科或通用": "Cross-curricular / general",
    "早期聊天模型（2022–2023，如 GPT-3.5）": "Early chat models (2022–23, e.g. GPT-3.5)",
    "GPT-4 级模型（2023–2024）": "GPT-4-class models (2023–24)", "推理与多模态模型（2025 起）": "Reasoning & multimodal models (2025–)",
    "出处未披露": "Not disclosed",
    "免费工具即可复现": "Free tools are enough", "需付费订阅或商业产品": "Needs a paid subscription or product",
    "需机构平台或定制开发": "Needs an institutional platform or custom build",
    "低": "Low", "中": "Medium", "高": "High", "是": "Yes", "否": "No", "不适用": "N/A",
    "任课教师": "Classroom teacher", "研究者兼任课教师": "Researcher who also teaches the course",
    "研究团队设计、教师实施": "Designed by researchers, delivered by teachers", "研究团队": "Research team",
    "学校或机构团队": "School or institution team", "学习者自主": "Learners on their own",
    "客观学业成绩": "Objective achievement", "迁移或延迟测验": "Transfer or delayed test", "表现性评估": "Performance assessment",
    "作品质量评分": "Rated work quality", "教师工作量": "Teacher workload", "行为与使用数据": "Behaviour & usage data",
    "自评与满意度": "Self-report & satisfaction", "定性访谈与观察": "Qualitative interviews & observation",
    "小班（≤30 人）": "Small class (≤30)", "常规班（31–60 人）": "Regular class (31–60)", "大班或大规模（>60 人）": "Large class (>60)",
    "大规模开放课程": "MOOC / open course", "个人自学": "Self-study", "教师个人使用": "Teacher's own use",
    "未回访": "Not yet revisited", "仍在使用": "Still in use", "已扩展": "Scaled up", "已停止": "Discontinued", "无法确认": "Could not confirm",
    "较强": "Strong", "中等": "Moderate", "初步": "Emerging",
}
COUNTRY_EN = {
    "中国": "China", "土耳其": "Türkiye", "尼日利亚": "Nigeria", "德国": "Germany", "新加坡": "Singapore", "日本": "Japan",
    "智利": "Chile", "泰国": "Thailand", "澳大利亚": "Australia", "美国": "United States", "英国": "United Kingdom",
    "荷兰": "Netherlands", "菲律宾": "Philippines", "韩国": "South Korea", "跨国（146 个国家）": "Multinational (146 countries)",
    "印度": "India", "印度尼西亚": "Indonesia", "越南": "Viet Nam", "巴西": "Brazil", "墨西哥": "Mexico", "肯尼亚": "Kenya",
    "加拿大": "Canada", "法国": "France", "西班牙": "Spain", "意大利": "Italy", "南非": "South Africa", "中国香港": "Hong Kong, China",
    "中国台湾": "Taiwan, China", "沙特阿拉伯": "Saudi Arabia", "伊朗": "Iran", "巴基斯坦": "Pakistan", "马来西亚": "Malaysia",
}


def en(v) -> str:
    if isinstance(v, list):
        return ", ".join(en(x) for x in v)
    return EN.get(str(v), str(v)) if v is not None else ""


def country_en(v) -> str:
    return COUNTRY_EN.get(str(v), str(v))
