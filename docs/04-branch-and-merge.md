# 第 4 章　分支与合并：并行开发不打架

> **一句话**：分支是一条独立的「平行时间线」，你在上面随便改，改好了再合并回主线 `main`。

![分支与合并：main 主线分出 feature 分支，改完再合并回来；下方是冲突标记的样子](../images/04-branch-merge.svg)

## 为什么需要分支

- `main` 是**主线**，应该随时保持「能用的状态」。
- 想加一个新功能、改一大段文档：开一个**分支**去折腾，做完了、验证没问题了，再合并回来。
- 做到一半不想做了？删掉分支就行，`main` 毫发无损。

这就像写文档时「另存一份副本去改」——但比副本高级得多：合并时 Git 会逐行对比两边，只把真正变化的部分合到一起。

## 几条命令玩转分支

```bash
git switch -c feature/learning-notes      # 新建并切换到分支（老写法：git checkout -b）
git branch                                # 看本地有哪些分支，带 * 的是当前分支
git switch main                           # 切回主线
git merge feature/learning-notes          # 在 main 上执行：把分支合并进来
git branch -d feature/learning-notes      # 合并完成后删掉分支
git push -u origin feature/learning-notes # 把分支推到 GitHub（-u 记住关联）
```

## 合并时发生了什么

在 `main` 上执行 `git merge 分支名`，Git 会比较两边：

- **情况 A：`main` 没动过** → **快进合并**（fast-forward），`main` 直接跟到分支的最新位置，干脆利落。
- **情况 B：两边各改各的** → Git 自动做**三方合并**，把两边不同的改动合到一起，生成一个合并提交。
- **情况 C：两边改了同一行** → Git 不知道听谁的，停下来让你决定：这就是**冲突（conflict）**。

## 冲突长什么样

冲突的文件里会出现这样的标记：

```text
<<<<<<< HEAD
这一行是 main 上的内容
=======
这一行是 feature/learning-notes 分支上的内容
>>>>>>> feature/learning-notes
```

解决只需要三步：

1. 打开文件，删掉 `<<<<<<<`、`=======`、`>>>>>>>` 这三行标记，留下你想要的内容（可以选一边，也可以把两边合成一句）。
2. `git add 文件名`，告诉 Git 冲突已解决。
3. `git commit`，Git 会帮你写好合并提交信息，直接保存即可。

**小技巧**：拿不准的时候，别怕改坏——冲突解决前随时可以 `git merge --abort` 取消这次合并，回到合并前的样子。

## 分支命名习惯

| 前缀 | 用途 | 例子 |
| --- | --- | --- |
| `feature/` | 新功能 | `feature/dark-mode` |
| `fix/` | 修 bug | `fix/login-error` |
| `docs/` | 文档改动 | `docs/add-chapter` |

- 一个分支只做一件事，做完就合并、删除。
- 名字用小写英文和短横线，别用中文和空格。

## 动手试试

1. 在 `hello-github` 里执行 `git switch -c docs/intro`，在 README 里加一段「关于我」，提交。
2. 执行 `git switch main`，再执行 `git merge docs/intro`，打开 README 看看内容已经进来了。
3. 故意制造一次冲突：在 `main` 和一条新分支上改**同一行**，合并时按上面三步解决它。

## 小结

- 分支 = 平行时间线；`main` 保持随时可用。
- 流程：`switch -c` 建分支 → 改 → commit → 切回 main → `merge` → 删分支。
- 冲突不可怕：改文件、删标记、`git add`、`git commit`。
- 下一章：把自己的分支交给团队评审，这就是 Pull Request。

---

[← 上一章：把仓库克隆到本地](03-git-basics.md)　·　[返回目录](../README.md)　·　[下一章：Pull Request：团队协作的核心 →](05-pull-request.md)
