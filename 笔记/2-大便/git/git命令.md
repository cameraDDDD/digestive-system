---
tags: [git]
date: 2026-07-29
source: ""
status: 大便
---



# git命令

[toc]

## git init

> 初始化仓库 

## git config --global user.name "cameraDD" git config --global user.email "kevin1511249859@outlook.com"
> 设置全局的用户名和邮箱

## git add 

> 添加文件到暂存区
>
> 参数：
>
> >  直接加文件名
> >
> >  .   可以替代文件名，表示添加当前目录及其所有子目录中的新文件和修改
> >
> >  -A 与`git add .`类似，此外还会添加删除的文件到暂存区


## git commit   

> 提交信息
>
> 参数:
>
> > -m "提示信息" 输入提交信息
> >
> > --allow-empty-message 免去提交信息
> >
> > -a 直接提交，无需添加到暂存区（不建议）
> >
> > --amend 修改提交信息，加上-m可以替换提交信息



## git branch -M main                                 
> 将当前分支重命名为`main`

## git remote add origin https://github.com/cameraDDDD/仓库名.git

> 关联github仓库
> `origin`可替换你想为远程仓库命的名,一个本地仓库可以关联多个远程仓库( SSH 格式地址为`git@github.com:cameraDDDD/仓库名.git`)

## git push -u 远程仓库名 分支名
> 推送
> 推送并设置推送分支为上游分支,后续推送使用`git push`即可

## git remote odd-url origin new-url
修改远程仓库地址

## git switch -c <name>
> 新建分支
> 此命令会将当前的分支复制到新建分支上。

相当于

```
git branch <name>
git checkout <name>
```
`<name>`指分支名称

## git checkout -b <name>

> 同上



## git switch <name>
> 效果同 `git checkout <name>` 
> 切换分支
> 注意,切换分支会重写工作区

## git checkout
> git checkout有很多用法，其中：
>
> ```
> git checkout -- <filename>
> ```
>
> 此命令会使用 HEAD 中的最新内容替换掉你的工作目录中的文件。已添加到暂存区的改动以及新文件都不会受到影响。

## git branch

> 查看当前分支

## git merge <name>

> 合并指定分支到当前分支

## git branch -d dev
> 删除分支

## git diff

> 查看工作区与当前仓库分支的差异
> diff后面可以加上分支指针名如HEAD
> 按'q'退出

## git status
> 查看工作区与暂存区的状态
> 参数
> > -s  表示short，以更简短的形式输出
> >
> > -b 显示当前分支的名称

## git log

> 参数
>
> > --oneline 使输出（哈希）简短一点
> >
> > --graph 以图表显示，像这样：![image-20250104202512288](C:\Users\kevin\Desktop\笔记\图片\image-20250104202512288.png)
> >
> > -数字 可以显示最近n条日志
> >
> > -p 显示每次提交的改动
> >
> > --stat 简短显示改动
> >
> > --pretty=fuller 显示更多的信息。包括AuthorDate和CommitDate

## git show

> 效果类似下面

## git cat-file

> 在 Git 中，文件的内容以 Blob（二进制大对象）的形式存储。如果知道文件对应的 Blob 对象的哈希值，就可以使用`git cat-file`查看文件内容。
>
> 参数：
>
> > -p 最常用的参数，以易读的方式输出文件内容，如Blob对象是文件夹（tree），则列出目录下的文件以及对应哈希值。如果是文本文件（blob），则会打印出来。
> >
> > -t 用于查看给定对象的类型。Git 对象主要有 blob（文件内容）、commit（提交信息）、tree（目录结构）这几种类型。



## git rev-parse

> 获取哈希值

## git reset

1. **基本概念**
   + `git reset`是一个功能强大的 Git 命令，用于将当前分支的 HEAD（当前工作目录所对应的提交）、索引（staging area）和工作目录（working directory）回退到指定状态。它主要用于撤销某些已经提交或者暂存的更改。
2. **三种模式**
   + --soft 模式
     + 这种模式只移动 HEAD 指针，而不会改变索引区和工作目录的内容。例如，如果你执行`git reset --soft HEAD~1`，它会将 HEAD 指针回退到上一个提交，但是你所做的修改（在工作目录和暂存区）仍然存在。这就好像你刚刚完成了上一个提交的修改，但是还没有暂存或者提交。
     + 假设你有三个提交 A、B、C，当前在 C 提交。执行`git reset --soft B`后，HEAD 指向 B，但你在 C 提交中的修改仍然在暂存区或者工作目录中，你可以重新编辑这些修改后再进行提交。
   + --mixed 模式（默认模式）
     + 此模式是`git reset`命令的默认模式。它不仅移动 HEAD 指针，还会重置索引区，但是工作目录的内容保持不变。例如，`git reset HEAD~1`（等同于`git reset --mixed HEAD~1`）会将 HEAD 指针和索引区回退到上一个提交，但是工作目录中的修改仍然存在。
     + 例如，你已经暂存了一些文件准备提交，但是你想取消暂存，就可以使用`git reset HEAD <file - names>`（这里的`HEAD`可以理解为重置的目标，<`file - names`> 是要取消暂存的文件名称）。这会把指定文件从暂存区移出，使其回到工作目录中，就好像这些文件从来没有被暂存过一样。
   + --hard 模式
     + 这是一种比较 “强硬” 的模式，它会同时移动 HEAD 指针、重置索引区，并且会修改工作目录的内容，使其与指定的提交完全一致。例如，`git reset --hard HEAD~1`会将 HEAD 指针、索引区和工作目录都回退到上一个提交，所有在这之后的修改都会丢失。
     + 假设你在一个错误的分支上做了很多修改，并且想要完全放弃这些修改，回到分支之前的状态，使用`git reset --hard`命令可以快速地清理这些不需要的修改。不过，在使用这种模式时要非常小心，因为它会不可逆地删除工作目录中的修改。
3. **应用场景**
   + **撤销暂存的文件**：如前面提到的，使用`git reset HEAD <file - names>`可以将已经暂存的文件取消暂存，让它们回到工作目录中，方便重新编辑或者重新考虑是否需要提交。
   + **回退提交**：当你发现最近的提交有错误或者不需要时，可以使用`git reset`来回退。如果只是想撤销提交，但保留修改，可以使用`--soft`模式；如果想撤销提交并且取消暂存，可以使用`--mixed`模式；如果想完全放弃这些修改，可以使用`--hard`模式。
   + **重置分支到特定状态**：如果一个分支偏离了你期望的状态，例如合并了错误的分支或者包含了不需要的提交，你可以使用`git reset`将分支重置到一个已知的良好状态，比如一个之前的标签或者特定的提交。



## git reflog

+ `git reflog`是一个非常有用的 Git 命令，它记录了 HEAD（当前工作目录所对应的提交）和分支引用在本地仓库中的更新历史。简单来说，它是你在本地仓库操作 Git 时的一个 “操作日志”。

## gitk --all

> 调用gitk浏览版本库

## git archive

[文件归档](文件归档.md)



## git blame

> 文件追溯
>
> 想要查看文件的某几行使用参数：
>
> -p n,m 如`git blame -L 6,+5 README`表示追溯README第6到第11行

## git bisect

> 二分查找
>
> 略显复杂，自行百度



## git cherry-pick

> 挑拣某个提交重放到当前工作分支，就好像在当前分支上直接进行提交。

## git rebase

> 变基
>
> 一个强大且综合的命令，
>
> 具体语法是git rebase --onto <base> <sinse> <till>
>
> 表示将<since>到<till>上的提交放到<base>上
>

## git -C

> 这是一个全局选项，它的核心作用是：**在不离开当前目录的情况下，临时“切换”到另一个目录去执行某条 Git 命令**。

```bash
git -C <path> <git-command> [args...]
```

这条命令可以**像 Git 在 `<path>` 目录中被启动一样去运行**

# 注意事项

## `git push`时开全局代理

要设置成全局模式

## 设置SSH key

把仓库改成私密可能会令`git push`失败,这时就需要设置SSH key

打开git bash运行下面命令

```text
ssh-keygen -t ed25519 -C "kevin1511249859@outlook.com"
```

+ -t 加密方式
+  -C 注释,一般写邮箱

一直点回车即可，之后会在你电脑的**用户目录**下 `.ssh/`生成秘钥文件，其中的 `id_rsa.pub`文件为公钥,复制出 `id_rsa.pub`文件中的内容，把它配置到github中即可,第一次用SSH地址提交时,***命令行会说无法确定主机的真实性,并问你是否继续,***这时输入yes就可以顺利提交了,成功后.ssh文件夹里会出现known_hosts文件.





