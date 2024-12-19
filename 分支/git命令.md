

# git命令

[toc]

## 初始化仓库

`git init` 

## 设置全局的用户名和邮箱

`git config --global user.name "cameraDD"`

`git config --global user.email "kevin1511249859@outlook.com"`

## 提交到本地仓库

`git commit -m "提示信息" `

## 免去提示信息

`git commit --allow-empty-message -m " "`  

## 添加当前目录及其所有子目录中的新文件和修改。

`git add .` 
## 添加所有更改，包括新文件、修改的文件***和删除的文件***。
`git add -A `

## 将当前分支重命名为`main`                                                            

`git branch -M main`

## 关联github仓库

`git remote add origin https://github.com/cameraDDDD/仓库名.git`      ,origin可替换你想为远程仓库命的名,一个本地仓库可以关联多个远程仓库( SSH 格式地址为`git@github.com:cameraDDDD/仓库名.git`)**注意有个冒号**

## 第一次推送
`git push -u origin main`这样就把main设置成了上游分支

## 后续推送
`git push`也可以写成git push +远程仓库名 +分支名如`git push evolve main`

## 修改仓库名称
`git remote set-url origin new-url`。



## 新建分支

`git checkout -b <name>` 等同于 `git switch -c <name>`

相当于

```
git branch <name>
git checkout <name>
```

`<name>`指分支名称

## 切换分支

`git checkout <name>`  等同于 `git switch <name>`

注意,切换分支时本地文件会被修改.



## 查看当前分支

`git branch`



## 合并指定分支到当前分支

`git merge <name>`



## 删除分支
`git branch -d dev`







## 查看修改

`git diff`






# 注意事项

## `git push`时开加速器会报错

卡了我很久,他妈的,我还以为要SSH密钥之类的东西,该死的墙.用SSH也没用,只要你开了加速器.

## 设置SSH key

把仓库改成私密可能会令`git push`失败,这时就需要设置SSH key

打开git bash运行下面命令

```text
ssh-keygen -t ed25519 -C "kevin1511249859@outlook.com"
```

+ -t 加密方式
+  -C 注释,一般写邮箱

一直点回车即可，之后会在你电脑的**用户目录**下 `.ssh/`生成秘钥文件，其中的 `id_rsa.pub`文件为公钥,复制出 `id_rsa.pub`文件中的内容，把它配置到github中即可,第一次用SSH地址提交时,***命令行会说无法确定主机的真实性,并问你是否继续,***这时输入yes就可以顺利提交了,成功后.ssh文件夹里会出现known_hosts文件.





