# 第 7 章　GitHub Pages：把作品放到网上

> **一句话**：GitHub Pages 把仓库里的静态文件（HTML、CSS、图片、JS）免费变成一个全世界都能访问的网址。

![GitHub Pages 发布流程：仓库文件经 Pages 发布，变成浏览器里的网址](../images/07-pages-publish.svg)

## 什么是「静态网站」

- 只由浏览器直接读取的文件组成：**HTML** 管内容，**CSS** 管样式，**图片和 JS** 管效果。
- 没有后台程序、不能跑数据库。个人主页、项目文档、简历、作品集、**这个教程**，都属于静态网站。
- 免费账号的 Pages 要求仓库是 **Public**；每月 100 GB 流量、每小时最多 10 次构建——个人使用绰绰有余。

## 两种发布方式

### 方式一：从分支发布（最简单，3 步）

1. 打开仓库 → **Settings** → 左侧栏 **Pages**。
2. **Source** 选 **Deploy from a branch**。
3. **Branch** 选 `main`，文件夹选 `/ (root)`（或者 `/docs`），点 **Save**。

等 1–2 分钟，刷新这个页面，顶部就会出现你的网址。

### 方式二：用 GitHub Actions 发布（更灵活）

**Settings** → **Pages** → **Source** 选 **GitHub Actions**。仓库里的工作流会在每次 push 后自动打包并部署。本仓库的 `.github/workflows/pages.yml` 就是现成的例子，第 8 章逐行讲解。

## 你的网址长什么样

| 仓库名 | 网址 |
| --- | --- |
| `hello-github`（普通项目仓库） | `https://你的用户名.github.io/hello-github/` |
| `你的用户名.github.io`（用户主页仓库） | `https://你的用户名.github.io/` |

- 仓库里必须有 **`index.html`**（或 `index.md`）作为首页。
- 部署状态和失败原因在仓库的 **Actions** 标签页里看，每次部署对应一条 `pages build and deployment` 记录。

## 几个容易踩的坑

- **改了文件没反应**：等 1–2 分钟；或者去 Actions 看构建是不是还在跑。记得要 push 到设置里指定的分支（通常是 `main`）才生效。
- **文件名大小写**：Pages 区分大小写，`Images/a.png` 和 `images/a.png` 是两个不同的地址。
- **跳过 Jekyll 处理**：GitHub Pages 默认会用 Jekyll 处理一遍文件。纯静态站点在根目录放一个空的 **`.nojekyll`** 文件就能跳过，省去不少莫名其妙的构建失败（本仓库就有）。
- **绑定自己的域名**：**Settings** → **Pages** → **Custom domain**，填域名后按提示去域名服务商那里加一条 CNAME 记录，再勾选 **Enforce HTTPS**。

## 这个教程仓库就是例子

根目录有 `index.html`，`images/` 里是 SVG 图解，`docs/` 里是 Markdown，再加一个 `.nojekyll`。把这个仓库推到 GitHub，打开 Pages 开关、选 `main` / `/ (root)`，教程网站就上线了。

## 动手试试

1. 给自己的 `hello-github` 加一个 `index.html`，写一个标题和一段自我介绍。
2. 按方式一开启 Pages，等 1 分钟，用浏览器打开你的网址。
3. 改一行字，commit + push，刷新网页看看变化。

## 小结

- Pages 免费托管静态网站：HTML + CSS + 图片 + JS。
- 开启方式：Settings → Pages → 选分支和文件夹 → Save；网址是 `https://用户名.github.io/仓库名/`。
- 仓库要有 `index.html`；纯静态站点加 `.nojekyll`；部署状态看 Actions。
- 下一章：让 push 之后的一切自动发生。

---

[← 上一章：Issue 与 Projects](06-issue-and-projects.md)　·　[返回目录](../README.md)　·　[下一章：GitHub Actions：让重复劳动自动化 →](08-github-actions.md)
