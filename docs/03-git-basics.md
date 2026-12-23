# 第 3 章　把仓库克隆到本地：Git 的基本循环

> **一句话**：在电脑上改文件，然后 `add → commit → push` 三步送到 GitHub；别人改了，用 `pull` 拉回来。

![Git 的四个区域与常用命令：工作区、暂存区、本地仓库、远程仓库](../images/03-git-workflow.svg)

## 先装好 Git

1. 打开 [git-scm.com](https://git-scm.com) 下载安装包，一路「下一步」即可。Windows 会顺带装上 **Git Bash**（一个像黑框终端的工具），后面的命令都在里面敲。
2. 打开终端，验证安装：

```bash
git --version
# 输出类似：git version 2.46.0
```

3. 第一次使用，先「自报家门」（只需设置一次，信息会写进每次提交里）：

```bash
git config --global user.name "你的名字"
git config --global user.email "你注册 GitHub 用的邮箱"
```

## 克隆：把仓库搬到自己电脑

打开第 2 章建好的 `hello-github` 仓库，点绿色 **`<> Code`** 按钮 → **HTTPS** → 复制地址，然后在终端里：

```bash
git clone https://github.com/你的用户名/hello-github.git
cd hello-github
ls
```

- **克隆（clone）** = 把整个仓库连同完整历史下载到本地。
- 克隆只需要做一次。以后同步改动用 `git pull` 就够了。

## 四个区域，一张图记住

看上面的图，Git 把文件的生命周期分成四个地方：

| 区域 | 是什么 | 打个比方 |
| --- | --- | --- |
| **工作区** | 你眼前能编辑的文件 | 桌上的草稿纸 |
| **暂存区**（Staging） | 准备提交的改动 | 购物车，结账前还能反悔 |
| **本地仓库**（`.git`） | 已保存的提交历史 | 家里的档案柜 |
| **远程仓库**（GitHub） | 云端那一份 | 公司共享的保险柜 |

## 每天都会用的五条命令

```bash
git status              # 看看现在是什么状态（最常用！）
git add 文件名           # 把改动放进暂存区（git add . 表示全部放进去）
git commit -m "说明"     # 打包成一个提交，存进本地历史
git push                # 推送到 GitHub
git pull                # 把 GitHub 上的新改动拉下来
```

**完整走一遍**：在 `hello-github` 文件夹里新建 `notes.md`，写三行字，然后：

```bash
git status
# 会看到 notes.md 是红色的「未跟踪文件」

git add notes.md
git commit -m "添加第一篇学习笔记"

git push
# 第一次推送会弹出浏览器，登录 GitHub 授权即可
```

回到 GitHub 网页刷新，`notes.md` 已经出现在文件列表里了。

## 提交信息怎么写

- 动词开头，说清「做了什么」：`添加第 1 天学习笔记`、`修复 README 里的错别字`、`删除测试文件`。
- 别写 `update`、`修改一下`、`111`——三个月后的你自己都看不懂。
- 一次提交只做一件事，出了问题好回退。

## 常见问题

- **`git status` 里一片红？** 说明有改动还没 `add`，正常，按流程走就行。
- **push 被拒绝（rejected）？** 说明 GitHub 上有你本地没有的提交。先 `git pull` 合并下来，再 `git push`。
- **改错了想撤销？** 还没 commit：`git restore 文件名`；已经 commit 但没 push：`git reset --soft HEAD~1` 退回上一次提交，改动保留。
- **第一次 push 卡住？** 确认浏览器里点了授权；或检查 `git config --global user.email` 是否和 GitHub 账号邮箱一致。

## 动手试试

1. clone 自己的 `hello-github` 仓库，进入文件夹。
2. 新建 `notes.md` 写三行字，走一遍 `add → commit → push`，到网页上确认文件出现。
3. 在网页上直接编辑 README 加一行，回本地执行 `git pull`，打开 README 看看变化。

## 小结

- 本地四个区域：工作区 → 暂存区 → 本地仓库 → 远程仓库。
- 核心循环：**改文件 → `git add` → `git commit` → `git push`**；同步别人的改动用 `git pull`。
- `git status` 是你最好的朋友，拿不准的时候先敲它。
- 下一章：用分支并行开发，再安全地合并。

---

[← 上一章：创建你的第一个仓库](02-first-repository.md)　·　[返回目录](../README.md)　·　[下一章：分支与合并 →](04-branch-and-merge.md)
