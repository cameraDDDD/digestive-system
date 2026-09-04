---
description: 检查笔记标签和状态合规性，然后创建 git 提交并推送
allowed-tools: Bash(git add:*), Bash(git status:*), Bash(git commit:*), Bash(git diff:*), Bash(git log:*), Bash(python .scripts/check.py:*), Bash(git -c http.proxy=http://127.0.0.1:7897 push:*), AskUserQuestion
---

## 提交流程

按以下顺序执行，任何一步失败则停止并报告错误：

### 1. 合规检查

```
python .scripts/check.py
```

如果退出码非 0，停止提交流程并向用户展示问题列表。

### 2. 收集变更信息

- 运行 `git status` 查看所有变更
- 运行 `git diff` 查看暂存和未暂存的变更
- 运行 `git log --oneline -10` 查看最近提交风格
- 运行 `git add -A` 暂存所有变更

### 3. 确认提交信息

根据变更内容撰写简洁的中文提交信息，使用 AskUserQuestion 工具向用户展示拟定的提交信息，并询问是否需要修改：

- 问题：展示拟定的 commit message，询问用户是否需要修改
- 选项示例：
  - "直接提交该信息"（推荐）
  - "我需要修改"

如果用户选择需要修改，请用户给出修改意见后重新拟定提交信息，并再次使用 AskUserQuestion 工具确认，直到用户确认无需修改为止。

### 4. 创建提交

用户确认提交信息后：

- 使用确认后的提交信息创建 git 提交
- 运行 `git status` 确认提交成功

### 5. 推送远程

提交成功后自动推送（本机直连 GitHub 会被重置，必须走本地代理 `127.0.0.1:7897`）：

```
git -c http.proxy=http://127.0.0.1:7897 push
```

- 使用一次性代理参数，不要把代理写入 git 配置
- 如果推送失败，先确认代理端口是否在监听（如 `netstat -ano | grep 7897`），重试一次后仍失败则停止并报告错误
