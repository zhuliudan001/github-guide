# GitHub 图文入门

**写给完全没碰过 GitHub 的你：8 章、9 张手绘图，每章 10 分钟，读完就能上手。**

---

![GitHub 图文入门：从本地电脑到 GitHub，再到 GitHub Pages](images/hero.svg)

这份教程不假设你懂命令行、懂编程。我们只做一件事：**把 GitHub 最重要的几个概念，用图和例子讲清楚**。每章都有三样东西——一张图、一段人话、一个动手小练习。

**在线阅读**：[图文版](https://zhuliudan001.github.io/github-guide/) ｜ [文字版](https://zhuliudan001.github.io/github-guide/text.html)（点击 README.md 或 docs/ 下的 Markdown 链接会自动进入文字版对应章节）

- 离线阅读（单页图文版）：双击根目录的 [`index.html`](index.html)
- 文字版：就是 `docs/` 目录下的 8 个 Markdown 文件（线上由它们生成 `text.html`）

## 目录

| 章节 | 你会学到 | 配图 |
| --- | --- | --- |
| [第 1 章　GitHub 到底是什么？](docs/01-what-is-github.md) | Git 和 GitHub 的区别，以及 8 个最常听到的词 | ![Git 与 GitHub](images/01-git-vs-github.svg) |
| [第 2 章　创建你的第一个仓库](docs/02-first-repository.md) | 新建仓库、认识仓库页面、写一份 README | ![仓库页面导览](images/02-repo-anatomy.svg) |
| [第 3 章　把仓库克隆到本地](docs/03-git-basics.md) | clone / add / commit / push / pull 的基本循环 | ![Git 基本循环](images/03-git-workflow.svg) |
| [第 4 章　分支与合并](docs/04-branch-and-merge.md) | 用分支并行开发，遇到冲突怎么办 | ![分支与合并](images/04-branch-merge.svg) |
| [第 5 章　Pull Request：协作的核心](docs/05-pull-request.md) | Fork、发起 PR、代码审查、合并 | ![Pull Request 流程](images/05-pull-request-flow.svg) |
| [第 6 章　Issue 与 Projects](docs/06-issue-and-projects.md) | 用 Issue 记录问题，用 Projects 管理进度 | ![Issue 生命周期](images/06-issue-lifecycle.svg) |
| [第 7 章　GitHub Pages：把作品放到网上](docs/07-github-pages.md) | 免费把静态网站发布到互联网 | ![GitHub Pages 发布](images/07-pages-publish.svg) |
| [第 8 章　GitHub Actions：让重复劳动自动化](docs/08-github-actions.md) | 写一个工作流，让每次提交自动部署 | ![Actions 流水线](images/08-actions-pipeline.svg) |

## 怎么读

1. **先通读第 1 章**，把 Git 和 GitHub 的关系弄明白。
2. **边读边做**：每章末尾都有一个「动手试试」，照着敲一遍，比读三遍都管用。
3. **卡住了就回到图**：每张图都对应一章的核心内容，先看图，再看字。

## 本地预览

不需要安装任何依赖：

```bash
# 方式一：直接双击 index.html

# 方式二：起一个本地服务器（推荐）
python -m http.server 8000
# 然后打开 http://localhost:8000
```

## 仓库结构

```text
.
├── README.md                 # 你正在看的这份说明
├── index.html                # 单页图文版教程（零依赖、可离线打开）
├── docs/                     # 8 章文字版教程（Markdown）
│   ├── 01-what-is-github.md
│   ├── 02-first-repository.md
│   ├── 03-git-basics.md
│   ├── 04-branch-and-merge.md
│   ├── 05-pull-request.md
│   ├── 06-issue-and-projects.md
│   ├── 07-github-pages.md
│   └── 08-github-actions.md
├── images/                   # 手绘风 SVG 图解（纯手写 SVG，无外部依赖）
│   ├── hero.svg
│   ├── 01-git-vs-github.svg
│   ├── 02-repo-anatomy.svg
│   ├── 03-git-workflow.svg
│   ├── 04-branch-merge.svg
│   ├── 05-pull-request-flow.svg
│   ├── 06-issue-lifecycle.svg
│   ├── 07-pages-publish.svg
│   └── 08-actions-pipeline.svg
├── .github/workflows/pages.yml  # 第 8 章的示例：自动部署 Pages 的工作流
├── .nojekyll                 # 告诉 GitHub Pages 不要用 Jekyll 处理文件
└── LICENSE                   # MIT 许可，随便拿去改、拿去用
```

## 学完之后

- 回到自己的 GitHub 主页，把这份仓库 **Fork** 一份，改改 README 试试。
- 按第 7 章开启 GitHub Pages，你就有自己的第一个网站了。
- 遇到问题，就在仓库里开一个 **Issue**——第 6 章教过你。

## 许可

[MIT](LICENSE) © 2026 LiuDan_Zhu
