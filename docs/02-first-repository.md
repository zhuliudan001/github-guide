# 第 2 章　创建你的第一个仓库

> **一句话**：仓库（Repository）= 一个项目的文件夹 + 它从出生到现在的全部历史记录。

![仓库页面导览：仓库名、标签页、绿色 Code 按钮、文件列表与 README](../images/02-repo-anatomy.svg)

## 仓库里装了什么

一个仓库包含两样东西：

1. **你放进来的文件**：代码、文档、图片、配置……任何东西。
2. **历史记录**：每次提交的完整快照，存在一个隐藏的 `.git` 文件夹里。平时你不需要碰它，Git 会自动维护。

仓库可以小到只有一个 README 文件，也可以大到几万个文件。第 2 章我们就从最小的开始。

## 五步建好第一个仓库

1. 登录 GitHub，点页面右上角的 **`+`** → **New repository**。
2. **Repository name** 填：`hello-github`。
3. **Description** 写一句话，比如：`我的第一个 GitHub 仓库`。
4. 可见性选 **Public**（公开，免费功能齐全，以后开 Pages 也需要）或 **Private**（私有，只有你和你邀请的人能看）。
5. 勾选 **Add a README file**，点绿色的 **Create repository** 按钮。

恭喜，仓库建好了。

## 认识仓库页面

对照上面的图，仓库首页有 6 个关键区域：

| 标注 | 位置 | 作用 |
| --- | --- | --- |
| 仓库名 | 页面左上角 | `你的用户名/hello-github`，项目唯一的名字 |
| 标签页 | 仓库名下方 | **Code**（代码）、**Issues**（问题）、**Pull requests**（合并请求）、**Actions**（自动化）、**Projects**（看板）、**Settings**（设置） |
| 绿色 `<> Code` 按钮 | 文件列表右上方 | 克隆地址藏在这里，第 3 章会用到 |
| 文件列表 | 页面中间 | 仓库里的文件和文件夹，显示最近一次修改信息 |
| README | 文件列表下方 | 仓库的「门面」，访客第一眼看到的内容 |
| Watch / Fork / Star | 页面右上角 | 关注动态 / 复制到自己账号 / 点赞收藏 |

## 写一份像样的 README

`README.md` 是用 **Markdown** 写的纯文本文件，GitHub 会自动把它排版渲染并显示在仓库首页。最常用的语法只有 6 种：

````markdown
# 一级标题
## 二级标题

- 列表项
- 另一项

**加粗文字**、`行内代码`、*斜体*

[链接文字](https://example.com)

![图片说明](images/demo.png)

```bash
echo "代码块"
```
````

**怎么修改**：点开 `README.md` → 点右上角的铅笔图标 → 直接改 → 点右上角 **Commit changes** → 再点一次确认。

一份好的 README 回答三个问题就够了：

1. **这是什么？**——一句话说清项目是做什么的。
2. **怎么用？**——安装、运行、示例。
3. **怎么联系我？**——邮箱或社交账号。

## 动手试试

1. 建一个名为 `hello-github` 的公开仓库，勾选 **Add a README file**。
2. 点铅笔编辑 README，用一级标题、列表和链接写三行自我介绍，提交保存。
3. 回到仓库首页看看修改是否生效；点文件列表右上角的 **History**，能看到刚才那次修改的记录。

## 常见问题

- **仓库名可以改吗？** 可以：**Settings** → **General** → **Repository name**。
- **选错了 Public / Private？** **Settings** → **General** → 拉到最下面的 **Danger Zone** 可以改可见性。
- **仓库能删吗？** 能，但删除不可恢复：**Settings** → **Danger Zone** → **Delete this repository**，按提示输入仓库名确认。

## 小结

- 仓库 = 文件 + 历史，是 GitHub 上一切的基本单位。
- 仓库首页重点认识：标签页、绿色 `<> Code` 按钮、README、Watch / Fork / Star。
- README 是仓库的门面，用 Markdown 写，改完直接 Commit。
- 下一章，把仓库搬到自己的电脑上。

---

[← 上一章：GitHub 到底是什么？](01-what-is-github.md)　·　[返回目录](../README.md)　·　[下一章：把仓库克隆到本地 →](03-git-basics.md)
