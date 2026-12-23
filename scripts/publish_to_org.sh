#!/usr/bin/env bash
# 把维护源仓库 main 的当前内容发布到公开仓库 oMygpt/ai-teaching-cases（单向，一次一个 commit）。
#
# 用法：bash scripts/publish_to_org.sh            # 校验 → 同步 → 推送
#       DRY_RUN=1 bash scripts/publish_to_org.sh  # 只显示会改动哪些文件，不推送
#
# 规则：
#   - 只能在 main 上、工作区干净、且已推送到 origin 时发布；发布前跑校验并确认生成文件最新。
#   - 公开仓库在上次 "sync: " 提交之后如果有外来提交（别人合并的 PR、网页上直接修改），脚本会停下，
#     请先把需要的改动合并回源仓库，再用 ABSORBED=1 重新运行（见 docs/publishing.md）。
#   - 公开仓库的提交作者固定为 noreply 地址，不使用本机 git 配置的邮箱。
set -euo pipefail

PUBLIC_REPO="${PUBLIC_REPO:-https://github.com/oMygpt/ai-teaching-cases.git}"
AUTHOR_NAME="${PUBLISH_AUTHOR_NAME:-alonegg}"
AUTHOR_EMAIL="${PUBLISH_AUTHOR_EMAIL:-alonegg@users.noreply.github.com}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

die() { echo "停止：$*" >&2; exit 1; }

[ "$(git rev-parse --abbrev-ref HEAD)" = "main" ] || die "请切换到 main 分支"
git diff --quiet && git diff --cached --quiet || die "工作区有未提交的改动"
git fetch -q origin main
[ "$(git rev-parse HEAD)" = "$(git rev-parse origin/main)" ] || die "本地 main 与 origin/main 不一致，请先 pull 或 push"

python3 scripts/validate_cases.py >/dev/null || die "校验未通过，运行 python3 scripts/validate_cases.py 查看"
python3 scripts/validate_cases.py --index >/dev/null
git diff --quiet || die "生成的索引或数据不是最新的，请提交 validate_cases.py --index 的结果后再发布"

SHA="$(git rev-parse --short HEAD)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
git clone -q "$PUBLIC_REPO" "$TMP/pub" 2>/dev/null || die "无法克隆 $PUBLIC_REPO"
cd "$TMP/pub"

if git rev-parse -q --verify HEAD >/dev/null; then
  last_sync="$(git log --format=%H --grep='^sync: ' -n 1 || true)"
  range="${last_sync:+$last_sync..}HEAD"
  foreign="$(git log --format='%h %an %s' "$range" | head -10 || true)"
  if [ -n "$foreign" ] && [ -z "${ABSORBED:-}" ]; then
    die "公开仓库在上次同步之后有外来提交（PR 合并或网页修改）：
$foreign
请先把需要的改动合并回源仓库并推送，然后用 ABSORBED=1 重新运行本脚本（见 docs/publishing.md）。"
  fi
fi

find . -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
git -C "$ROOT" archive HEAD | tar -x -C .
git add -A
if git diff --cached --quiet; then
  echo "公开仓库已是最新（源 ${SHA}），无需发布"
  exit 0
fi
echo "将要发布的改动（源 ${SHA}）："
git diff --cached --stat | tail -15
if [ -n "${DRY_RUN:-}" ]; then
  echo "DRY_RUN：未推送"
  exit 0
fi
git -c user.name="$AUTHOR_NAME" -c user.email="$AUTHOR_EMAIL" commit -q -m "sync: source ${SHA}"
git push -q origin HEAD:main
echo "已发布到 ${PUBLIC_REPO%.git}（源 ${SHA}）。网站由公开仓库的 Actions 自动部署。"
