---
tags: [C语言]
date: 2026-07-29
source: ""
status: 大便
---

# `gcc`命令

## 预处理:主要是包含头文件.展开宏定义

`gcc -E hello.c -o hello.i` 用记事本打开.i文件可以看到MinGW的地址

## 生成汇编代码

`gcc -S hello.i -o hello.s`

## 编译汇编

`gcc -c hello.s -o hello.o`

## 链接

`gcc hello.o -o hello`

## 一步完成上面四个步骤

`gcc hello.c -o hello`