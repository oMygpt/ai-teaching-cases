# 发布流程：维护仓库与公开仓库

> English summary at the end.

| 仓库 | 可见性 | 用途 |
|---|---|---|
| [oMygpt/ai-teaching-cases](https://github.com/oMygpt/ai-teaching-cases) | 公开 | 对外发布：读者、Issue、投稿、网站、引用 |
| 维护源仓库（alonegg/ai-teaching-cases） | 私有 | 日常编辑、自动采集与初筛、Notion 同步；完整的编辑历史 |

同步是**单向**的：维护源仓库 → 公开仓库，每次发布在公开仓库上形成一个 `sync: source <源提交>` 提交。

## 发布

在维护源仓库的 `main` 上（已合并、已推送）运行：

```bash
DRY_RUN=1 bash scripts/publish_to_org.sh   # 先看会改哪些文件
bash scripts/publish_to_org.sh             # 发布
```

脚本会：检查在 `main` 上且已推送 → 运行校验 → 确认索引与数据已重新生成 → 把源仓库当前内容整体同步到公开仓库 → 推送。公开仓库的 Actions 随后自动部署网站。

提交作者固定为 `alonegg <alonegg@users.noreply.github.com>`，不会用到本机 git 配置的个人邮箱。

## 公开仓库上的贡献怎么办

Issue（线索、实践笔记、纠错）都在公开仓库处理，编者把处理结果写进维护源仓库，下次发布时同步出去。

如果有人在公开仓库提了 PR 并被合并，或者有人在网页上直接改了文件，公开仓库在上次同步之后就会有外来提交。**此时发布脚本会停下**，防止把这些改动覆盖掉。处理方法：

```bash
# 在维护源仓库中
git remote add public https://github.com/oMygpt/ai-teaching-cases.git   # 只需一次
git fetch public main
git log --oneline --invert-grep --grep='^sync: ' public/main           # 看有哪些外来提交
git diff HEAD public/main -- . ':!data' ':!INDEX.md' ':!INDEX.en.md'   # 看具体改了什么
```

把需要的改动在维护源仓库中提交（在提交信息里注明贡献者），推送后运行：

```bash
ABSORBED=1 bash scripts/publish_to_org.sh
```

这次发布会用维护源仓库的内容覆盖公开仓库，外来提交仍保留在公开仓库的历史中，贡献记录不会丢失。

更省事的做法：**公开仓库不直接合并 PR**，在 PR 中说明“已在源仓库采纳，下次发布生效”后关闭。

## 不发布的内容

发布的是维护源仓库 `main` 上**所有被 git 跟踪的文件**。不想公开的内容不要提交到 `main`；本地日志、抓取原文等已在 `.gitignore` 中排除。

---

## English summary

The public repository **oMygpt/ai-teaching-cases** is published one-way from a private maintenance repository, which holds the full editing history, the intake pipeline and Notion sync. `bash scripts/publish_to_org.sh` validates, regenerates, and pushes the current content as a single `sync: source <sha>` commit authored with a noreply address; the public repo's Actions then deploy the site. Issues and contributions are handled on the public repo and incorporated into the maintenance repo by the curators. If the public repo has commits that did not come from a sync, the script stops so they are not overwritten.
