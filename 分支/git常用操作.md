# git常用操作

*斜体*步骤表示可省略

## 将多个提交合并成一个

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
