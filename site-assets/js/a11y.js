// 主题没有提供的两处无障碍属性：搜索对话框的名称；英文页面的语言标记。
(function () {
  "use strict";
  function apply() {
    var search = document.querySelector(".md-search[role=dialog]");
    if (search) search.setAttribute("aria-label", "搜索 Search");
    var en = /\/en\/|\.en\.html$/.test(location.pathname);
    document.documentElement.lang = en ? "en" : "zh";
  }
  if (typeof window.document$ !== "undefined" && window.document$.subscribe) window.document$.subscribe(apply);
  else document.addEventListener("DOMContentLoaded", apply);
})();
