// 进阶路线自测：第一个回答“还没有”的问题就是建议起点。不保存、不上传任何回答。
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

  function boot() {
    var root = document.getElementById("atc-roadmap");
    if (!root || root.getAttribute("data-ready")) return;
    root.setAttribute("data-ready", "1");
    var questions = Array.prototype.map.call(root.querySelectorAll("li"), function (li) {
      return li.textContent.split("→")[0].trim();
    });
    var headings = Array.prototype.filter.call(document.querySelectorAll(".md-content h2"), function (h) {
      return /^阶段 \d/.test(h.textContent);
    });
    if (!questions.length || headings.length !== questions.length) return;

    var answers = [], result = el("p", { "aria-live": "polite", "class": "atc-result" });
    function update() {
      result.textContent = "";
      var first = -1;
      for (var i = 0; i < questions.length; i++) {
        if (answers[i] === undefined) return;
        if (!answers[i]) { first = i; break; }
      }
      if (first < 0) {
        result.appendChild(document.createTextNode("五个阶段你都做过了。欢迎把经验写成实践笔记，帮下一位老师。"));
        return;
      }
      var h = headings[first];
      result.appendChild(document.createTextNode("建议从这里开始："));
      result.appendChild(el("a", { href: "#" + h.id, text: h.textContent.replace("¶", "") }));
    }

    var form = el("div", { "class": "atc-quiz" }, [el("p", {}, [el("strong", { text: "5 题自测" })])]);
    questions.forEach(function (q, i) {
      var set = el("fieldset", {}, [el("legend", { text: (i + 1) + ". " + q })]);
      [["做过", true], ["还没有", false]].forEach(function (o) {
        var input = el("input", { type: "radio", name: "atc-q" + i });
        input.addEventListener("change", function () { answers[i] = o[1]; update(); });
        set.appendChild(el("label", {}, [input, document.createTextNode(" " + o[0])]));
      });
      form.appendChild(set);
    });
    form.appendChild(result);
    root.textContent = "";
    root.appendChild(form);
  }
  if (typeof window.document$ !== "undefined" && window.document$.subscribe) window.document$.subscribe(boot);
  else document.addEventListener("DOMContentLoaded", boot);
})();
