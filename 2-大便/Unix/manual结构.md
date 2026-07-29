---
tags: [Unix]
date: 2026-07-29
source: ""
status: 大便
---

# manual结构

> Read the fucking manual

## NAME

一个单行的命令或功能摘要

使用

```shell
man -f 或 whatis
```

可以仅显示手册的NAME小节

括号里的数字表示所在手册的章节号

使用

```shell
man -k 或 apropos
```

搜索所有NAME(单行命令描述),不区分大小写,查找包含特定字符串的描述

## SYNOPSIS

本节说明命令的语法,这是如何使用命令的权威性解释,包括选项和参数

## DISCRIPTION

该节是最大的一部分,通常占说明书页的主体位置,该节的目的是解释所需知道的大多数细节,包括如何使用选项,在一些系统上,把该节分为DISCRIPTION和OPTIONS

## FILES

该命令所使用的文件的名称,可以忽略它

## SEE ALSO

这一节非常重要,它可以指出手册中可以**查询更多信息**的其它地方

## ENVIRONMENT

描述程序使用的环境变量

## AUTHOR

**开发者**

## DIAGNOSTICS

本节包含两种类型的信息

1. 对可能的错误消息进行解释
2. 对错误代码进行解释

## BUGS

说明程序中可能存在的bug