#!/usr/bin/env bash
# 备用方案：本地构建网站并推送到公开仓库的 gh-pages 分支。
# 只在公开仓库的 GitHub Actions 不可用时使用，并需要把 Pages 来源改为 gh-pages 分支，见 docs/site.md。
# 用法：bash scripts/deploy_site_local.sh   （需要已安装 pyyaml、mkdocs<2、mkdocs-material，并已登录可推送本仓库）
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
python3 scripts/validate_cases.py
python3 scripts/build_site.py
mkdocs build -f mkdocs.gen.yml --strict
touch site/.nojekyll
SHA="$(git rev-parse --short HEAD)"
REMOTE="${PUBLIC_REPO:-https://github.com/oMygpt/ai-teaching-cases.git}"
TMP="$(mktemp -d)"
cp -R site/. "$TMP/"
cd "$TMP"
git init -q -b gh-pages
git add -A
git -c user.name=alonegg -c user.email=alonegg@users.noreply.github.com \
    commit -q -m "Deploy site from ${SHA}"
git push -q -f "$REMOTE" gh-pages
rm -rf "$TMP"
echo "已发布 ${SHA} 到 gh-pages；约 1 分钟后在 https://omygpt.github.io/ai-teaching-cases/ 生效"
