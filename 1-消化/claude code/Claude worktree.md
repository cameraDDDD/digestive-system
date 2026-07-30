---
tags: [claude code]
date: 2026-07-29
source: ""
status: 消化
---

# Claude worktree

> Claude Code配合Git的worktree特性，可以并行的使用多个agent推进项目

## 创建worktree

通过 ` /worktree create feature`命令创建一个worktree，不行就使用git原生命令，*或者可以直接用自然语言叫Claude新建一个worktree并切换到这个新分支*

```bash
ccx --worktree
```

使用claude worktree命令，会在.claude下创建一个隔离的目录，相当于当前项目的一个复制品，但是共享一个.git目录，使得agent在不同的目录修改，不会彼此影响

## 查看分支

要查看现有的worktree，可以使用命令

```bash
git worktree list
```

## 合并分支

代码写完后输入`/worktree-exit`切回主分支，然后使用`/worktree merge feature`合并分支



