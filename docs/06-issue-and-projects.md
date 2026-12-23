# 第 6 章　Issue 与 Projects：把想法和问题管起来

> **一句话**：Issue 是仓库里的一张「任务卡片」——问题、想法、待办都能记，能讨论，还能被 PR 自动关闭。

![Issue 的生命周期：Open、讨论、关联 PR、Closed；右侧是 Projects 看板](../images/06-issue-lifecycle.svg)

## Issue 里有什么

对照上面的图，一张 Issue 由这些部分组成：

| 部分 | 作用 | 例子 |
| --- | --- | --- |
| **标题** | 一句话说清问题 | `首页图片加载不出来` |
| **正文** | 用 Markdown 写详情，可以贴截图 | 背景、步骤、期望、实际 |
| **Assignees（指派）** | 这件事谁来做 | 点右侧齿轮选人 |
| **Labels（标签）** | 给 Issue 分类 | `bug`（红）、`enhancement`（蓝）、`documentation`、`good first issue` |
| **Projects** | 放进哪个看板 | 第 6 章下半部分的看板 |
| **Milestone（里程碑）** | 属于哪个阶段目标 | `v1.0` |

## 开一个 Issue

仓库页 → **Issues** 标签 → **New issue** → 填标题和正文 → 在右侧选 **Labels**、**Assignees** → 点 **Submit new issue**。

- 标签可以自己建：**Issues** → **Labels** → **New label**，选颜色、填名字。
- GitHub 新仓库通常自带 `bug`、`documentation`、`enhancement`、`good first issue`、`help wanted`、`question` 等默认标签。

## 关闭 Issue 的两种方式

1. **手动关闭**：在 Issue 底部点 **Close as completed**（做完了）或 **Close as not planned**（不做了）。
2. **自动关闭**：在 PR 说明或提交信息里写「关键字 + 编号」，PR 合并时 Issue 自动关闭：

   ```text
   Closes #12
   Fixes #12
   Resolves #12
   ```

   `#12` 是 Issue 的编号（在标题旁边能看到）。关键字不区分大小写，一个 PR 可以写多行关闭多个 Issue。

## Projects：把 Issue 排成看板

- 仓库顶部 **Projects** 标签 → **New project** → 选 **Board**（看板）布局。
- 建三列：**Todo**（待办）、**In Progress**（进行中）、**Done**（已完成）。
- 把 Issue 加进项目，然后拖着卡片在三列之间移动。
- 适合小团队和个人待办：一眼看清「有什么、谁在做、做完了没」。

## 怎样写出别人愿意回的 Issue

- **标题具体**：别写「出问题了」，写「登录页点击提交按钮没有反应」。
- **复现步骤编号列出**：1. 点这里 2. 再点那里 3. 看到……
- **期望结果 vs 实际结果**：各写一行，清楚明了。
- **附上环境**：截图、系统版本、浏览器版本。
- **先搜一下**：很可能已经有人提过同样的问题，在旧 Issue 下补充更受欢迎。

## 动手试试

1. 在 `hello-github` 里开 3 个 Issue：一个错别字、一个想加的功能、一个疑问。
2. 新建 `todo`、`bug`、`enhancement` 三个标签，分别贴到对应的 Issue 上。
3. 新建一个 PR，说明里写 `Closes #1`（把 1 换成你的错别字 Issue 编号），合并后回 Issues 看它自动变成了 Closed。

## 小结

- Issue = 任务卡片：标题、正文、Labels、Assignees、Projects、Milestone。
- 关闭方式：手动 Close，或在 PR 里写 `Closes #编号` 自动关闭。
- Projects 看板把 Issue 变成 Todo / In Progress / Done 三列，进度一目了然。
- 下一章：把仓库变成一个真正的网站。

---

[← 上一章：Pull Request：团队协作的核心](05-pull-request.md)　·　[返回目录](../README.md)　·　[下一章：GitHub Pages：把作品放到网上 →](07-github-pages.md)
