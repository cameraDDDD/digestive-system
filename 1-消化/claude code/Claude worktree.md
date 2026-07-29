---
tags: [claude code]
date: 2026-07-29
source: ""
status: 消化
---

# Claude worktree

> claude worktree就是在.claude下创建一个隔离的目录，相当于当前项目的一个复制品，但是共享一个.git目录

通过`/worktree create feature`命令创建一个worktree，不行就使用git原生命令

代码写完后输入`/worktree-exit`切回主分支，然后使用`/worktree merge feature`合并分支

