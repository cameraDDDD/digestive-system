---
tags: [git]
date: 2026-07-29
source: ""
status: 大便
---

# git标签

> 在git中,tag可以用来给某次提交打上具体的标记,可以看作是项目的里程碑,也可以看作某次提交的别名

## 轻量标签

```bash
git tag v1.0
```

只打一个名字,不含具体信息,相当于commit的别名

## 注解标签

```bash
git tag -a v1.0 -m "xxx-Version"
```

### 打标签到某个特定提交

```bash
git tag -a v1.0 <commit-id> -m "说明文字"
```



## 查看标签
查看所有标签

```bash
git tag 
```

查看标签的详细信息

```bash
git show v1.0
```



## 推送标签

推送单个标签

```bash
git push origin v1.0
```

推送所有标签

```bash
git push origin --tags
```



## 删除标签

本地删除

```bash
git tag -d v1.0
```

远程标签

```bash
git push origin :refs/tags/v1.0
```



## 查看标签类型

```bash
git cat-file -t v1.0
```

如果返回的是 `tag`：说明是**注解标签**

如果返回的是 `commit`：说明是**轻量标签**



## 回滚到某个版本

```bash
git checkout v1.0
```

