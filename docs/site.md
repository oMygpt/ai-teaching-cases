# 网站

网站用 [MkDocs Material](https://squidfunk.github.io/mkdocs-material/) 从仓库内容生成，部署到 GitHub Pages。仓库仍是唯一的数据源：网站上的每一页都来自仓库里的 Markdown，不要直接改网站。

## 本地预览

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install pyyaml "mkdocs>=1.6,<2" "mkdocs-material>=9.5,<10"  # MkDocs 2.0 不兼容插件，先固定 1.x
python3 scripts/build_site.py          # 生成 _site_src/ 与 mkdocs.gen.yml
mkdocs serve -f mkdocs.gen.yml         # 打开 http://127.0.0.1:8000
mkdocs build -f mkdocs.gen.yml --strict  # 构建到 site/，有失效链接时报错
```

`_site_src/`、`site/`、`mkdocs.gen.yml` 都是生成物，已写进 `.gitignore`。

## build_site.py 做了什么

- 把案例卡、模式页、工具包、实践笔记、研究速递、多语言版本、通讯、报告和部分 docs 复制进 `_site_src/`。
- 网站首页来自只用于网站的模板 `web/home.md`、`web/home.en.md`（链接按网站路径写，统计、学科入口和最新案例由脚本填充）；`README.md` / `README.en.md` 成为“项目概览”页 `overview.html` / `en/overview.html`；`INDEX.md` / `INDEX.en.md` 成为案例索引页。
- 仓库文档里指向本网站的绝对链接（`https://omygpt.github.io/ai-teaching-cases/…`）在网站里改成相对链接，所以 GitHub 上和网站上都能点。
- 重写相对链接：目标页面也在网站里，就改成网站内链接；不在网站里（脚本、表单配置等），就改成 GitHub 上的链接。
- 每张案例卡标题下插入“案例速览”表：学段、国家、学科、AI 角色、证据、证据强度、是否撤掉 AI 测过、实施者、模型时代、成本、核查日期。
- 生成**案例浏览**页（中文 `browse.html`、英文 `en/browse.html`）：读取 `data/cases.json`，可以按学段、AI 角色、学科、成本、证据强度筛选，可以只看撤掉 AI 测过的、只看任课教师实施的，并显示每个案例的速读卡。
- 生成**专题页** `topics/`（按学科、学段、AI 用途，列出效果、最大的坑、相关模式和工具）和英文 `en/topics.html`；**避坑清单** `pitfalls.html` / `en/pitfalls.html`；**标签页** `tags.html`（Material tags 插件，读取案例卡的 `tags`）。
- 每张案例卡末尾插入“相关内容”：相关模式（来自模式页的 `cases` / `counter_cases`）、提到该案例的工具包物料、其他语言版本、同专题、引用格式和纠错链接；速读卡“效果如何”写进页面描述（搜索引擎和分享预览用）。
- 生成带导航的 `mkdocs.gen.yml`（继承 `mkdocs.yml`）。
- 不加载 Google Fonts、不放统计脚本；有打印样式（隐藏导航，适合“打印 / 存为 PDF”）。设计依据见 [网站设计](site-design.md)。

## 部署

网站发布在公开仓库 **oMygpt/ai-teaching-cases**：https://omygpt.github.io/ai-teaching-cases/

- 内容用 `bash scripts/publish_to_org.sh` 从维护源仓库同步到公开仓库（见 [publishing.md](publishing.md)）。
- 公开仓库每次 `main` 更新时，`.github/workflows/pages.yml` 自动构建并部署（Settings → Pages → Source 为 GitHub Actions）。这个工作流只在公开仓库运行。
- `.github/workflows/validate.yml` 在每个 PR 上校验案例卡，并检查生成文件是否最新。
- **备用**：公开仓库的 Actions 不可用时，把 Pages 来源改为 `gh-pages` 分支，再运行 `bash scripts/deploy_site_local.sh` 在本地构建并推送。

## 不进入网站的内容

`candidates/`（线索池）、`scripts/`、`sources/`、`templates/`、`docs/notion-sync.md`、`docs/channels-strategy.md`。它们留在仓库中，网站上需要时链接到 GitHub。

---

The site is built with MkDocs Material from the repository and deployed to GitHub Pages; the repository stays the single source of truth. Run `python3 scripts/build_site.py && mkdocs serve -f mkdocs.gen.yml` to preview. The public site lives in oMygpt/ai-teaching-cases and is deployed by its Actions workflow on every update to `main`; `scripts/deploy_site_local.sh` is a fallback if Actions is unavailable.
