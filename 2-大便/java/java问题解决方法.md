---
tags: [java]
date: 2026-07-29
source: ""
status: 大便
---

# java问题解决方法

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

