# 第 5 章　Pull Request：团队协作的核心

> **一句话**：Pull Request（PR）= 一份「请把我这个分支的改动合并进去」的申请，顺便让所有人评审、讨论、留下记录。

![Pull Request 的完整流程：Fork、建分支、提交推送、发起 PR、审查、合并](../images/05-pull-request-flow.svg)

## 先分清两种情况

| 场景 | 怎么做 |
| --- | --- |
| **自己的仓库** | 建分支 → 推送 → 发 PR → 自己合并（也推荐走 PR，留个记录） |
| **别人的仓库**（你没有写权限） | 先 **Fork** 复制到自己账号 → 在自己那份上改 → 向原仓库发 PR |
| **同一仓库的协作者** | 直接建分支推送，不用 Fork |

**Fork 和 clone 的区别**：Fork 是在 GitHub 网站上「复制一份仓库到自己账号下」；clone 是「把仓库下载到本地电脑」。通常先 Fork，再 clone 自己 Fork 出来的那份。

## 完整流程（6 步）

1. **Fork**（没有写权限时）：打开原仓库，点右上角 **Fork**，你的账号下就多了一份同名仓库。
2. **建分支**：在本地执行 `git switch -c fix/typo`。
3. **提交并推送**：
   ```bash
   git add .
   git commit -m "修复 README 中的错别字"
   git push -u origin fix/typo
   ```
4. **发起 PR**：推送后网页上会出现黄色的 **Compare & pull request** 按钮；也可以到 **Pull requests** → **New pull request**，选好 **base**（要合到哪个分支）和 **compare**（从哪个分支来），写标题和说明，点 **Create pull request**。
5. **审查（Review）**：审查者在 **Files changed** 里逐行评论，有三种态度：**Comment**（提意见）、**Approve**（批准）、**Request changes**（要求修改）。你在原分支上继续提交，PR 会自动更新。
6. **合并（Merge）**：点 **Merge pull request**。有三种方式：
   - **Create a merge commit**：保留完整的分支历史（默认）
   - **Squash and merge**：把分支上的多个提交压成一个，历史更干净
   - **Rebase and merge**：排成一条直线，不留合并节点

   合并后，页面会提示删除分支，点 **Delete branch** 即可。

## 一份好 PR 长什么样

- **标题具体**：`修复 README 中失效的教程链接`，而不是 `更新`。
- **说明写三件事**：改了什么、为什么改、怎么验证。
- **小**：一个 PR 只做一件事，改动越少越容易被审、越快被合。
- **关联 Issue**：在说明里写 `Closes #3`，合并时自动关闭第 3 号 Issue（第 6 章细讲）。
- **草稿**：还没写完可以先点 **Create draft pull request**，写完再点 **Ready for review**。

## 动手试试

1. 在 `hello-github` 里新建分支 `fix/readme`，改一句 README 并推送到 GitHub。
2. 在网页上点 **Compare & pull request**，标题写「补充 README」，说明写三行：改了什么、为什么、怎么验证。
3. 在 **Files changed** 里给自己留一条评论，然后点 **Merge pull request** → **Confirm merge**，删除分支，回 **Code** 页看看提交历史里的合并记录。

## 小结

- PR 是「申请合并 + 评审讨论」的载体，是 GitHub 协作的核心。
- 没有写权限就先 Fork；流程：建分支 → commit → push → 发起 PR → Review → Merge。
- 好 PR = 小、目的单一、说明清楚、关联 Issue。
- 下一章：用 Issue 记录问题和任务。

---

[← 上一章：分支与合并](04-branch-and-merge.md)　·　[返回目录](../README.md)　·　[下一章：Issue 与 Projects →](06-issue-and-projects.md)
