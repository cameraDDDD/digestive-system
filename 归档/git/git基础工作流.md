# git 基础工作流

> 来自b站up主[码农高天](https://www.bilibili.com/video/BV19e4y1q7JJ?spm),命令的详细介绍见[git命令](git命令.md)



### 克隆远程仓库

`git clone https://github.com/cameraDDDD/note.git`

### 建立自己的分支

修改代码前，最好不要直接修改主分支，而是新建一个分支，在自己的分支上做修改，然后再合并到主分支。使用命令`git switch -c my-feature`。

### 修改代码

使用`git diff`查看未暂存文件所作的修改，然后`git add <文件名>`暂存文件，接着可以再使用`git diff`确保目标文件都已暂存，接着`git commit -m "message"`提交到本地仓库，以上过程可以在上传到远程仓库前重复多次。

### 提交代码到远程仓库

使用`git push origin my_feature`提交代码到远程仓库。

==此时，若远端代码在我们提交前更新，我们需要==

### 把远端的main同步到local main

使用`git pull origin main`拉取。

### 回到feature branch

`git switch my_feature`

### 在feature branch上进行合并

用`git rebase main`来合并分支到main

### 将合并后的feature branch上传

由于合并后代码改变，所以在命令中加上`-f`参数，`git push -f origin my_feature`强行push。

### 在github上进行Squash and Merge

squash的意思是，将分支上的所有改变视为一个改变。

### 删除远程分支和本地分支

对于远程仓库，可以在github上直接删除，也可以使用命令

`git push origin --delete my_feature`

对于本地仓库，使用`git branch -D my_feature`

### 拉取最新代码

`git pull origin main`自此结束