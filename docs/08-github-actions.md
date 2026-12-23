# 第 8 章　GitHub Actions：让重复劳动自动化

> **一句话**：GitHub Actions 是你写在仓库里的「自动流水线」——发生某件事（比如 push）时，自动执行一串命令。

![GitHub Actions 工作流：git push 触发工作流，依次执行各个步骤，最后部署上线](../images/08-actions-pipeline.svg)

## 三个关键词

| 词 | 是什么 | 在哪写 |
| --- | --- | --- |
| **Workflow（工作流）** | 一条自动化流水线，对应一个 YAML 文件 | `.github/workflows/` 目录，文件名随意，如 `hello.yml` |
| **Event（触发事件）** | 什么时候跑 | `on:` 后面写 `push`、`pull_request`、`workflow_dispatch`（网页上手动点按钮）等 |
| **Job / Step（任务 / 步骤）** | 跑在什么系统上、按顺序做什么 | job 用 `runs-on: ubuntu-latest` 指定系统；steps 里要么 `uses:` 现成的 action，要么 `run:` 一行 shell 命令 |

## 第一个工作流：打个招呼

新建 `.github/workflows/hello.yml`：

```yaml
name: Hello Actions

on: [push, workflow_dispatch]

jobs:
  greet:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4      # 把仓库代码拿到这台机器上
      - name: 打印问候
        run: |
          echo "你好，GitHub Actions！"
          ls -la
```

提交并推送后，打开仓库的 **Actions** 标签页，点进这次运行，就能看到每一步的实时日志。

## 第二个工作流：自动部署 Pages（本仓库自带）

本仓库的 `.github/workflows/pages.yml` 就是完整例子：

```yaml
name: Deploy to GitHub Pages

on:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: read
  pages: write
  id-token: write

concurrency:
  group: pages
  cancel-in-progress: false

jobs:
  deploy:
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Setup Pages
        uses: actions/configure-pages@v5

      - name: Upload artifact
        uses: actions/upload-pages-artifact@v3
        with:
          path: .

      - name: Deploy to GitHub Pages
        id: deployment
        uses: actions/deploy-pages@v4
```

逐段看：

- **触发**：push 到 `main` 时自动运行，也可以在 Actions 页面手动触发（`workflow_dispatch`）。
- **`permissions`**：给工作流令牌的最小权限——读代码、写 Pages、写身份令牌，这三项必须写。
- **`concurrency`**：同一时间只允许一次 Pages 部署，避免两次部署打架。
- **四个步骤**：拿到代码（checkout）→ 配置 Pages（configure-pages）→ 把仓库根目录打包成站点文件（upload-pages-artifact，`path: .`）→ 部署上线（deploy-pages）。
- **`environment.url`**：部署完成后，网址会显示在这次运行的摘要里。

用之前记得：**Settings** → **Pages** → **Source** 选 **GitHub Actions**。

> 版本号（如 `@v4`、`@v5`）是写作时的稳定版本；GitHub 的 Pages 设置页可以直接生成最新的官方模板，照着替换即可。

## 实用的小习惯

- **看日志排错**：Actions 页面里红色叉号点进去，展开失败的那一步，报错通常写得很直白。
- **别把密钥写进 YAML**：放到 **Settings** → **Secrets and variables** → **Actions**，在 YAML 里用 `${{ secrets.名字 }}` 引用。
- **常见触发场景**：push 时跑测试、PR 时检查格式、定时任务（`schedule:` + cron 表达式）、手动触发（`workflow_dispatch`）。
- **免费额度**：公开仓库使用标准 runner 不扣分钟数；私有仓库每月 2000 分钟，个人使用足够。

## 动手试试

1. 在 `hello-github` 里新建 `.github/workflows/hello.yml`，内容用上面的「打招呼」示例。
2. commit + push，打开 **Actions** 标签页，点开运行记录看日志。
3. 改一下 `echo` 里的文字再 push，看它自动又跑了一遍。

## 恭喜你学完了

从 Git 与 GitHub 的区别，到建仓库、本地提交、分支合并、PR 协作、Issue 管理，再到 Pages 上线和 Actions 自动化——你已经把 GitHub 最常用的部分走了一遍。

现在：把这份教程仓库 **Fork** 一份，改掉 README，开启 Pages，得到一个属于你自己的网址吧。

## 小结

- Workflow = `.github/workflows/*.yml`；由 `on:` 事件触发；job 里按顺序执行 steps（`uses` 或 `run`）。
- 自动部署 Pages 的四个步骤：checkout → configure-pages → upload-pages-artifact → deploy-pages。
- 密钥放 Secrets，日志在 Actions 标签页看。

---

[← 上一章：GitHub Pages：把作品放到网上](07-github-pages.md)　·　[返回目录](../README.md)
