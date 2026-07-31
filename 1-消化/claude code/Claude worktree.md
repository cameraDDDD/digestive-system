---
tags: [claude code]
date: 2026-07-29
source: ""
status: 消化
---

# Claude worktree

> 使用worktree特性，可以并行的使用多个agent推进项目

## 创建worktree

通过 ` /worktree create feature`命令创建一个worktree，不行就使用git原生命令，*或者可以直接用自然语言叫Claude新建一个worktree并切换到这个新分支*

```bash
ccx --worktree
```

使用claude worktree命令，会在.claude下创建一个隔离的目录，相当于当前项目的一个复制品，但是共享一个.git目录，使得agent在不同的目录修改，不会彼此影响

若没有指定名称，则Claude会自动生成一个，目录名默认与分支同名

## 查看分支

要查看现有的worktree，可以使用命令

```bash
git worktree list
```

## 合并分支

合并前，需要切换到主分支，然后跟git原生命令一样merge到主分支，

或者用自然语言

```txt
切换回主分支帮我合并这个worktree
```

## 删除分支

合并后需删除分支

直接删除目录

```bash
git worktree remove .claude/worktree/project-feature-a
```

上面的命令只会删除目录，不会删除分支，还需执行命令删除一次分支

```bash
git branch -d project-feature-a
```

或者叫Claude帮你删除worktree
