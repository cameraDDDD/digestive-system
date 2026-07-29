---
tags: [git]
date: 2026-07-29
source: ""
status: 大便
---

# git 基础工作流

> 来自b站up主[码农高天](https://www.bilibili.com/video/BV19e4y1q7JJ?spm),命令的详细介绍见[git命令](git命令.md)



### 克隆远程仓库

创建一个文件夹，把自己建立的远程仓库拉取到本地。

`git clone https://github.com/cameraDDDD/note.git`

### 建立自己的分支

修改代码前，最好不要直接修改主分支，而是新建一个分支，在自己的分支上做修改，然后再合并到主分支,这样在与别人的修改产生冲突时可以更好合并，使用命令`git switch -c my-feature`新建`my-feature`分支，分支名称随意。

使用命令`git branch`查看当前分支，可以发现控制台输出`my-feature`而不是`main`（`gitee`上可能为`master`），因为`git switch -c`命令已经自动新建并切换到了个人分支。![image-20250408142759811](C:\Users\kevin\Desktop\笔记\归档\图片\image-20250408142759811.png)

### 修改代码

在拉取下来的文件夹中做一些修改，添加文件或编辑文件都可以。

然后使用`git diff`查看未暂存文件所作的修改，![image-20250408142931896](C:\Users\kevin\Desktop\笔记\归档\图片\image-20250408142931896.png)

然后`git add <文件名>`暂存文件，接着可以再使用`git diff`确保目标文件都已暂存，接着`git commit -m "提交信息"`提交到本地仓库，以上过程可以在上传到远程仓库前重复多次。

![image-20250408143520586](C:\Users\kevin\Desktop\笔记\归档\图片\image-20250408143520586.png)

如果你在本地提交多次，在上传时想把多个提交合并成一次，可以看文末的小技巧。

### 提交代码到远程仓库

使用`git push origin my-feature`提交代码到远程仓库。在一般



==此时，若远端代码在我们提交前更新，为了同步他人的修改，同时合并自己的分支，接下来进行如下操作==:



### 把远端的main同步到local main

使用`git pull origin main`拉取远程仓库上最新的main分支，此时如果用`switch main`切回main分支，在资源管理器查看，可以发现main分支已经被其他协作者修改。



### 在feature branch上进行合并

使用`switch my-feature`切换回个人分支，用`git rebase main`变基，也就是以`main`分支为基底将当前分支的更改重新应用到main分支上。此时，若冲突比较复杂，git无法自动解决冲突，git会修改并提醒我们冲突文件，

![image-20250408162425119](C:\Users\kevin\Desktop\笔记\归档\图片\image-20250408162425119.png)同时，git会在`.git`目录下生成一个`rebase-merge`文件夹![image-20250408151354155](C:\Users\kevin\Desktop\笔记\归档\图片\image-20250408151354155.png)



手动查看冲突文件，能看到具体哪些文件存在冲突。会看到类似 `<<<<<<< HEAD` 、`=======` 、`>>>>>>> update README.md` 这样的标记。`<<<<<<< HEAD` 到 `=======` 之间是当前分支内容 ，`=======` 到 `>>>>>>> update README.md` 是 `main` 分支对应内容。根据实际需求编辑文件，保留期望的代码，删除冲突标记。此时我们需要手动进行修改。

![image-20250408162623253](C:\Users\kevin\Desktop\笔记\归档\图片\image-20250408162623253.png)

手动合并为

![image-20250408162749692](C:\Users\kevin\Desktop\笔记\归档\图片\image-20250408162749692.png)

然后使用`git add <文件名>`暂存，接着使用`git rebase --continue`命令重复直到所有冲突解决

如果全部冲突解决，git会自动结束变基![image-20250408163413463](C:\Users\kevin\Desktop\笔记\归档\图片\image-20250408163413463.png)

同时，`.git`目录下的`rebase-merge`文件夹也将被git自动删除。

最后，`git commit -m "合并代码"`提交合并后的代码到本地。

### 将合并后的feature branch上传

由于合并后代码改变，所以在命令中加上`-f`参数，`git push -f origin my-feature`强行push。

### 删除远程分支和本地分支

对于远程仓库，可以在github上直接删除，也可以使用命令

`git push origin --delete my-feature`

对于本地仓库，使用`git branch -D my-feature`

### 拉取最新代码

`git pull origin main`自此结束