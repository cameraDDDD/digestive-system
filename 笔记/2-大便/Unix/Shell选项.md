---
tags: [Unix]
date: 2026-07-29
source: ""
status: 大便
---

# Shell选项

## shell选项:set -o,set +o

> o代表option

对CShell来说，可以用shell变量控制shell的各个方面，对于Bourne shell家族来说，则需要使用shell选项。

shell选项就像on/off开关一样，控制着shell的方方面面

例如：

```shell
ksh -m
```

启动一个ksh,并打开monitor选项

除了上面的方法外，还有一种打开或关闭shell选项的方式，就是使用set -o（打开）、set +o（复位）

上面的命令等价于

```shell
ksh
set -o monitor
```

刚开始时，使用-o打开选项，使用+o关闭选项可能看起来有些奇怪

在Bash中，有一个特殊的命令shopt收录了拓展的选项

可以使用

```shell
set -o | less #或set +o | less
```

来查看选项的当前值，可以看到选项就这么点

### 例子

防止误触^D退出shell

```shell
set -o ignoreeof 
```



一般情况，需要关心的选项只有ignoreeof、monitor和noclobber以及emacs和vi