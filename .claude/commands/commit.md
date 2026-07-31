---
description: 检查笔记标签和状态合规性，然后创建 git 提交
allowed-tools: Bash(git add:*), Bash(git status:*), Bash(git commit:*), Bash(git diff:*), Bash(git log:*), Bash(python .scripts/check.py:*)
---

## 提交流程

按以下顺序执行，任何一步失败则停止并报告错误：

### 1. 合规检查

```
python .scripts/check.py
```

如果退出码非 0，停止提交流程并向用户展示问题列表。

### 2. 创建 git 提交

如果检查通过，执行 git commit：

- 运行 `git status` 查看所有变更
- 运行 `git diff` 查看暂存和未暂存的变更
- 运行 `git log --oneline -10` 查看最近提交风格
- 使用 `git add -A` 暂存所有变更
- 根据变更内容撰写简洁的中文提交信息并创建提交
- 运行 `git status` 确认提交成功
