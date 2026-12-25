// 提示词速查与填空：读取 data/prompts.json（由 scripts/build_site.py 从提示词库 Markdown 生成）。
// 页面上的所有内容只用 textContent 写入；填写的内容不离开浏览器。
(function () {
  "use strict";

  function el(tag, attrs, children) {
    var e = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) {
      if (k === "text") e.textContent = attrs[k]; else e.setAttribute(k, attrs[k]);
    });
    (children || []).forEach(function (c) { if (c) e.appendChild(c); });
    return e;
  }

  // 方括号里是要替换的内容；全大写的是英文提示词里的小标题，不算。
  // 同名的 [年级] 共用一个输入框；[粘贴] 这类每处内容不同，各给一个多行框，用前面的文字做标签。
  var RE = /\[([^\[\]\n]{1,80})\]/g;
  var LONG = /^(粘贴|paste|老师填写|teacher fills)/i;

  function isHeading(key) { return !key.trim() || /^[A-Z][A-Z \u2013-]+(for you only)?$/.test(key); }

  function parse(text) {
    var fields = [], parts = [], last = 0, used = {}, m;
    RE.lastIndex = 0;
    while ((m = RE.exec(text))) {
      var key = m[1];
      if (isHeading(key)) continue;
      var long = LONG.test(key), id = long ? key + "#" + fields.length : key;
      parts.push(text.slice(last, m.index), { id: id, raw: m[0] });
      last = m.index + m[0].length;
      if (used[id]) continue;
      used[id] = true;
      var label = key;
      if (long) {
        var lines = text.slice(0, m.index).split("\n");
        var before = lines.pop().replace(/\[[^\[\]\n]{1,80}\]/g, "").trim() || (lines.pop() || "").trim();
        before = before.replace(/[:：]\s*$/, "").slice(-30);
        if (before) label = before + "（" + key + "）";
      }
      fields.push({ id: id, label: label, long: long });
    }
    parts.push(text.slice(last));
    return { fields: fields, parts: parts };
  }

  function fill(parsed, values) {
    return parsed.parts.map(function (x) { return typeof x === "string" ? x : values[x.id] || x.raw; }).join("");
  }

  function copy(text, button, output) {
    function done() {
      button.textContent = "已复制 ✓";
      setTimeout(function () { button.textContent = "复制"; }, 1500);
    }
    function manual() {
      var r = document.createRange();
      r.selectNodeContents(output);
      var s = window.getSelection();
      s.removeAllRanges(); s.addRange(r);
      button.textContent = "已选中，请手动复制";
    }
    if (navigator.clipboard) navigator.clipboard.writeText(text).then(done, manual);
    else manual();
  }

  function card(p) {
    var lang = "zh", values = {};
    var box = el("details", { "class": "atc-prompt", id: p.id.toLowerCase() });
    box.appendChild(el("summary", {}, [
      el("strong", { text: p.id + " " + p.title }),
      el("span", { "class": "atc-chip", text: p.who })
    ]));
    var body = el("div");
    box.appendChild(body);

    function draw() {
      body.textContent = "";
      var text = p[lang];
      body.appendChild(el("p", { "class": "atc-meta", text: (p.fit ? "适用：" + p.fit + " · " : "") + "来源：" + p.source }));
      if (!text) {
        body.appendChild(el("p", {}, [el("a", { href: p.url, text: "这一条的全文见原页面 →" })]));
        return;
      }
      var output = el("pre", { "class": "atc-output" });
      var form = el("div", { "class": "atc-fill" });
      var parsed = parse(text);
      parsed.fields.forEach(function (f) {
        var input = f.long ? el("textarea", { rows: "3", "aria-label": f.label })
          : el("input", { type: "text", "aria-label": f.label });
        input.placeholder = f.label;
        input.value = values[f.id] || "";
        input.addEventListener("input", function () { values[f.id] = input.value; output.textContent = fill(parsed, values); });
        form.appendChild(el("label", f.long ? { "class": "atc-wide" } : {}, [el("span", { text: f.label }), input]));
      });
      output.textContent = fill(parsed, values);
      var bCopy = el("button", { type: "button", "class": "md-button md-button--primary", text: "复制" });
      bCopy.addEventListener("click", function () { copy(output.textContent, bCopy, output); });
      var bar = el("p", { "class": "atc-bar" }, [bCopy]);
      if (p.en && p.zh) {
        var bLang = el("button", { type: "button", "class": "md-button", text: lang === "zh" ? "English" : "中文" });
        bLang.addEventListener("click", function () { lang = lang === "zh" ? "en" : "zh"; values = {}; draw(); });
        bar.appendChild(bLang);
      }
      bar.appendChild(el("a", { href: p.url, text: "依据与改动说明 →" }));
      body.appendChild(form);
      body.appendChild(output);
      body.appendChild(bar);
    }
    box.addEventListener("toggle", function () { if (box.open && !body.firstChild) draw(); });
    return box;
  }

  function render(root, prompts) {
    root.textContent = "";
    var q = el("input", { type: "search", placeholder: "搜索：小测、作文、家长、编程…", "aria-label": "搜索提示词" });
    var cat = el("select", { "aria-label": "类别" }, [el("option", { value: "", text: "全部类别" })]);
    var who = el("select", { "aria-label": "谁用" }, [
      el("option", { value: "", text: "老师和学生" }),
      el("option", { value: "teacher", text: "老师用" }),
      el("option", { value: "student", text: "学生用" })
    ]);
    prompts.map(function (p) { return p.category; })
      .filter(function (c, i, a) { return a.indexOf(c) === i; })
      .forEach(function (c) { cat.appendChild(el("option", { value: c, text: c })); });
    var count = el("p", { "class": "atc-count", "aria-live": "polite" });
    var list = el("div", { "class": "atc-list" });
    root.appendChild(el("div", { "class": "atc-controls" }, [q, cat, who]));
    root.appendChild(count);
    root.appendChild(list);
    var items = prompts.map(function (p) {
      var node = card(p);
      list.appendChild(node);
      return { p: p, node: node, hay: [p.id, p.title, p.category, p.who, p.fit, p.zh, p.en].join(" ").toLowerCase() };
    });
    function update() {
      var words = q.value.toLowerCase().split(/\s+/).filter(Boolean), n = 0;
      items.forEach(function (it) {
        var show = words.every(function (w) { return it.hay.indexOf(w) >= 0; }) &&
          (!cat.value || it.p.category === cat.value) &&
          (!who.value || it.p.audience.indexOf(who.value) >= 0);
        it.node.hidden = !show;
        if (show) n++;
      });
      count.textContent = n ? "共 " + n + " 条" : "没有符合条件的提示词";
    }
    q.addEventListener("input", update);
    cat.addEventListener("change", update);
    who.addEventListener("change", update);
    update();
    var target = location.hash && document.getElementById(location.hash.slice(1));
    if (target && target.tagName === "DETAILS") { target.open = true; target.scrollIntoView(); }
  }

  function boot() {
    var root = document.getElementById("atc-prompts");
    if (!root || root.getAttribute("data-ready")) return;
    root.setAttribute("data-ready", "1");
    fetch(root.getAttribute("data-json"))
      .then(function (r) { return r.json(); })
      .then(function (d) { render(root, d.prompts); })
      .catch(function () { root.textContent = "data/prompts.json 加载失败。"; });
  }
  if (typeof window.document$ !== "undefined" && window.document$.subscribe) window.document$.subscribe(boot);
  else document.addEventListener("DOMContentLoaded", boot);
})();
