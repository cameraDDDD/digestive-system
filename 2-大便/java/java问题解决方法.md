---
tags: [java]
date: 2026-07-29
source: ""
status: 大便
---

## vscode显示找不到主类

### 原因

更新了**Language Support for Java(TM) by Red Hat**插件,它改了vscode的配置

### 解决方法

按 **F1 -> Java: clean the Java language server workspace**

### 方法来源

https://github.com/microsoft/vscode-java-debug/issues/692

## vscode没有标红却显示`Build failed, do you want to continue?`

### 原因

包里有类重名了

## 中文乱码

### 原因

命令行的输入到`String`里已经乱了,就算命令行的编码是"UTF-8"也不行

<video src="C:\Users\kevin\Desktop\笔记\文档补充\视频\中文乱码.mp4"></video>

### 解决方法

短短一行

![image-20250519101632408](C:\Users\kevin\Desktop\笔记\文档补充\图片\image-20250519101632408.png)
