---
tags: [git]
date: 2026-07-29
source: ""
status: 大便
---

# git文件归档

git提供了一个归档命令，它可以将指定的提交、树或者工作目录的内容打包成一个归档文件，且不会将忽略文件，仓库包含其中。

```
git archive -o latest.zip HEAD
```

只将目录src和doc建立到归档partial.tar中

```
git archive -o partial.tar HEAD src doc
```

基于里程碑v1.0建立归档，并且为归档中的文件添加到目录前缀1.0

```
git archive --format=tar --prefix=1.0/v1.0 | gzip > foo-1.0 tar.gz
```

