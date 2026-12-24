// 案例浏览器：读取 data/cases.json，按条件筛选并显示教师速读卡。
// Case browser: reads data/cases.json, filters cases and shows teacher quick cards.
(function () {
  "use strict";

  var T = {
    zh: {
      search: "搜索标题、学科、国家、标签…", all: "全部", count: "共 {n} 个案例", none: "没有符合条件的案例",
      stage: "学段", ai_role: "AI 角色", subject_area: "学科", cost: "成本", minScore: "证据强度至少",
      tested: "只看撤掉 AI 后测过的", teacher: "只看任课教师实施的", reset: "清除筛选",
      score: "证据强度", open: "阅读全文", happened: "效果如何", tryit: "我可以怎么试", pitfall: "最大的坑",
      kHappened: "效果如何", kTry: "我可以怎么试", kPitfall: "最大的坑",
      cCost: "成本", cPrep: "教师准备", cTested: "撤掉 AI 测过",
      costMap: { "免费工具即可复现": "免费", "需付费订阅或商业产品": "付费", "需机构平台或定制开发": "需平台", "出处未披露": "未披露" },
      prepMap: { "低": "少", "中": "中", "高": "多" }
    },
    en: {
      search: "Search title, subject, country, tags…", all: "All", count: "{n} cases", none: "No matching cases",
      stage: "Stage", ai_role: "AI role", subject_area: "Subject", cost: "Cost", minScore: "Evidence score at least",
      tested: "Tested without AI only", teacher: "Classroom-teacher implemented only", reset: "Clear filters",
      score: "Evidence", open: "Read the case (Chinese, with English quick card)", happened: "What happened",
      tryit: "Try it yourself", pitfall: "Biggest pitfall",
      kHappened: "What happened", kTry: "Try it yourself", kPitfall: "Biggest pitfall",
      cCost: "Cost", cPrep: "Teacher prep", cTested: "Tested without AI",
      costMap: { "免费工具即可复现": "Free", "需付费订阅或商业产品": "Paid", "需机构平台或定制开发": "Platform", "出处未披露": "n/d" },
      prepMap: { "低": "Low", "中": "Medium", "高": "High" }
    }
  };
  var TEACHER = ["任课教师", "研究团队设计、教师实施"];

  function el(tag, attrs, children) {
    var e = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) {
      if (k === "text") e.textContent = attrs[k];
      else if (k === "html") e.innerHTML = attrs[k];
      else e.setAttribute(k, attrs[k]);
    });
    (children || []).forEach(function (c) { if (c) e.appendChild(c); });
    return e;
  }

  function uniq(cases, get) {
    var seen = {};
    cases.forEach(function (c) { var v = get(c); if (v) seen[v[0]] = v[1]; });
    return Object.keys(seen).sort().map(function (k) { return [k, seen[k]]; });
  }

  function pick(card, key) {
    if (!card) return "";
    var k = Object.keys(card).filter(function (x) { return x.indexOf(key) === 0; })[0];
    return k ? card[k] : "";
  }

  function init(root) {
    var lang = root.getAttribute("data-lang") || "zh";
    var t = T[lang];
    var siteRoot = root.getAttribute("data-root") || "";
    fetch(root.getAttribute("data-json"))
      .then(function (r) { return r.json(); })
      .then(function (data) { render(root, data.cases || [], lang, t, siteRoot); })
      .catch(function () { root.textContent = "data/cases.json could not be loaded."; });
  }

  function render(root, cases, lang, t, siteRoot) {
    var en = lang === "en";
    function label(c, field, sub) {
      var zh = sub ? (c[sub] || {})[field] : c[field];
      var e = (c.en || {})[field];
      return en ? (e || zh) : zh;
    }
    function select(name, options) {
      var s = el("select", { "aria-label": t[name], "data-f": name });
      s.appendChild(el("option", { value: "", text: t[name] + ": " + t.all }));
      options.forEach(function (o) { s.appendChild(el("option", { value: o[0], text: o[1] })); });
      return s;
    }
    var q = el("input", { type: "search", placeholder: t.search, "aria-label": t.search });
    var fStage = select("stage", uniq(cases, function (c) { return [c.stage, label(c, "stage")]; }));
    var fRole = select("ai_role", uniq(cases, function (c) { return [c.ai_role, label(c, "ai_role")]; }));
    var fSubj = select("subject_area", uniq(cases, function (c) { return [c.subject_area, label(c, "subject_area")]; }));
    var fCost = select("cost", uniq(cases, function (c) {
      var v = (c.practicality || {}).cost_access; return v ? [v, en ? (c.en || {}).cost_access || v : v] : null;
    }));
    var fScore = el("select", { "aria-label": t.minScore });
    [0, 1, 2, 3, 4, 5].forEach(function (n) { fScore.appendChild(el("option", { value: n, text: t.minScore + " " + n })); });
    var fTested = el("input", { type: "checkbox", id: "atc-tested" });
    var fTeacher = el("input", { type: "checkbox", id: "atc-teacher" });
    var reset = el("button", { type: "button", text: t.reset, "class": "md-button" });
    var count = el("p", { "class": "atc-count" });
    var list = el("div", { "class": "atc-list" });

    var controls = el("div", { "class": "atc-controls" }, [
      q, fStage, fRole, fSubj, fCost, fScore,
      el("label", { "for": "atc-tested" }, [fTested, document.createTextNode(" " + t.tested)]),
      el("label", { "for": "atc-teacher" }, [fTeacher, document.createTextNode(" " + t.teacher)]),
      reset
    ]);
    root.appendChild(controls);
    root.appendChild(count);
    root.appendChild(list);

    function matches(c) {
      var text = [c.id, c.title, c.title_en, c.subject, c.country_region, (c.en || {}).country_region,
        (c.tags || []).join(" ")].join(" ").toLowerCase();
      if (q.value && text.indexOf(q.value.toLowerCase()) < 0) return false;
      if (fStage.value && c.stage !== fStage.value) return false;
      if (fRole.value && c.ai_role !== fRole.value) return false;
      if (fSubj.value && c.subject_area !== fSubj.value) return false;
      if (fCost.value && (c.practicality || {}).cost_access !== fCost.value) return false;
      if ((c.evidence_score || 0) < Number(fScore.value)) return false;
      if (fTested.checked && (c.evidence_detail || {}).tested_without_ai !== "是") return false;
      if (fTeacher.checked && TEACHER.indexOf((c.evidence_detail || {}).implementer) < 0) return false;
      return true;
    }

    // EEF 式速览标识：成本、教师准备量、是否撤掉 AI 测过
    function chip(name, value, cls) {
      return el("span", { "class": "atc-chip " + (cls || ""), text: name + " " + value });
    }
    function glance(c) {
      var pr = c.practicality || {}, ed = c.evidence_detail || {};
      var tested = ed.tested_without_ai || "";
      var testedText = en ? ((c.en || {}).tested_without_ai || tested) : tested;
      return el("p", { "class": "atc-glance" }, [
        chip(t.cCost, t.costMap[pr.cost_access] || pr.cost_access || "–", pr.cost_access === "免费工具即可复现" ? "atc-good" : ""),
        chip(t.cPrep, t.prepMap[pr.teacher_prep] || pr.teacher_prep || "–", pr.teacher_prep === "低" ? "atc-good" : ""),
        chip(t.cTested, testedText || "–", tested === "是" ? "atc-good" : (tested === "否" ? "atc-warn" : ""))
      ]);
    }

    function card(c) {
      var qc = en ? c.quick_card_en : c.quick_card_zh;
      var href = siteRoot + c.path.replace(/\.md$/, ".html");
      var score = c.evidence_score || 0;
      var dots = new Array(score + 1).join("●") + new Array(6 - score).join("○");
      var meta = [label(c, "stage"), label(c, "country_region"), label(c, "subject_area"), label(c, "ai_role")].join(" · ");
      return el("article", { "class": "atc-card" }, [
        el("h3", {}, [el("a", { href: href, text: c.id + " " + (en ? c.title_en : c.title) })]),
        el("p", { "class": "atc-meta", text: meta }),
        el("p", { "class": "atc-score", text: t.score + " " + dots + " " + score + "/5 · " + label(c, "evidence_level") }),
        glance(c),
        el("p", {}, [el("strong", { text: t.happened + ": " }), document.createTextNode(pick(qc, t.kHappened))]),
        el("p", {}, [el("strong", { text: t.tryit + ": " }), document.createTextNode(pick(qc, t.kTry))]),
        el("p", {}, [el("strong", { text: t.pitfall + ": " }), document.createTextNode(pick(qc, t.kPitfall))]),
        el("p", {}, [el("a", { href: href, text: t.open + " →" })])
      ]);
    }

    function update() {
      var hits = cases.filter(matches).sort(function (a, b) {
        return (b.evidence_score || 0) - (a.evidence_score || 0) || (a.id < b.id ? -1 : 1);
      });
      list.innerHTML = "";
      hits.forEach(function (c) { list.appendChild(card(c)); });
      count.textContent = hits.length ? t.count.replace("{n}", hits.length) : t.none;
    }

    [q, fStage, fRole, fSubj, fCost, fScore, fTested, fTeacher].forEach(function (x) {
      x.addEventListener(x.tagName === "INPUT" && x.type === "search" ? "input" : "change", update);
    });
    reset.addEventListener("click", function () {
      q.value = ""; [fStage, fRole, fSubj, fCost].forEach(function (s) { s.value = ""; });
      fScore.value = "0"; fTested.checked = false; fTeacher.checked = false; update();
    });
    update();
  }

  function boot() {
    var root = document.getElementById("atc-browser");
    if (root && !root.getAttribute("data-ready")) { root.setAttribute("data-ready", "1"); init(root); }
  }
  // MkDocs Material 的即时导航会替换页面内容，用 document$ 订阅；没有时退回 DOMContentLoaded。
  if (typeof window.document$ !== "undefined" && window.document$.subscribe) window.document$.subscribe(boot);
  else document.addEventListener("DOMContentLoaded", boot);
})();
