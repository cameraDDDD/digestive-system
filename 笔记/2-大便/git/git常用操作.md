---
tags: [git]
date: 2026-07-29
source: ""
status: 大便
---

# git常用操作

*斜体*步骤表示可省略

### 1.将多个提交合并成一个

1. *查看想要合并的前n个提交*

   ```bash
   git log --stat --oneline -3
   ```
2. 使用 --soft参数调用重置命令,并查看版本状态和最新日志
   ```bash
   git reset --soft HEAD~3
   
   git status
   
   git log -1
   ```
3. 执行提交操作，即完成最新n个提交压缩为一个提交的操作
   ```bash
   git commit -m "super commit"
   ```
4. *看看提交日志*
   ```bash
   git log --stat --pretty=oneline -3
   ```

### 2.除去某个历史提交

假如现在有6个提交**A,B,C,D,E,F**

```mermaid
graph LR
	A((A))-->B((B))-->C((C))-->D((D))-->E((E))-->F((F));
```

我们想要将提交**D**删掉

1. *通过日志，可以看到被标记的六个提交*

   ```bash
   git log --oneline --decorate -6
   ```
   
2. 将指针头切换到**C**

   ```bash
   git checkout HEAD~4
   ```

3. 执行拣选操作将**E**提交在当前**HEAD**上重放

   ```bash
   git cherry-pick mian^
   ```

4. 同理，重放**F**

5. *通过日志可以看到，**D**提交已经不见了，还可以看到，最新两次的原始创作日期和提交日期不同。这是因为在 Git 中，`AuthorDate`是指作者创作提交（commit）内容的日期。它与`CommitDate`不同，`CommitDate`是提交实际被记录到仓库中的日期。*

   ```bash
   git log --oneline --decorate -6
   git log --pretty=fuller --decorate -2
   ```


6. 最重要的一步，将main分支重置到新的提交上

   ```bash
   git checkout main
   git reset --hard HEAD@{1}
   ```

   其中，HEAD@{1}使用了`reflog`的语法，表示HEAD的上一个指向的**提交对象**。可以通过`git reflog`查看HEAD的**日志**。

7. *最后，可以用`git --all`看看提交历史*



### 3.临时保存修改

假如我们正在**feature**分支上开发一个功能，突然要切换到**bugfix**分支上修复一个Bug，但是功能才写了一半，还不想提交。

1. 先将当前的修改临时保存起来

   ```bash
   git stash -u
   ```

   `-u`参数表示同时保存未跟踪的文件，ignore的文件除外

2. 切换到**bugfix**分支上修复Bug

   ```bash
   git checkout bugfix
   ```

3. 修复并提交后，切回**feature**分支

   ```bash
   git checkout feature
   ```

4. *看看刚才保存的记录*

   ```bash
   git stash list
   ```

   其中，`stash@{0}`表示最近一次保存的记录。

5. 恢复最近一次保存的修改，接着开发

   ```bash
   git stash pop --index
   ```

   其中，如果不使用`--index`参数，则git只会恢复工作区的状态，所有的改动都会变成未暂存状态

   加上`--index`，Git会将原来的暂存状态也一起恢复，更接近`stash`时的状态
   
   `pop`恢复成功后会删掉这条记录，发生冲突时会保留记录，需要手动解决冲突，之后再用`git stash drop`删除记录，假如想在恢复成功后也保留记录，可以用`git stash apply --index`
