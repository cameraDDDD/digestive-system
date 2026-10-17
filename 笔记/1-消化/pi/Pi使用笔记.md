---
tags: [pi]
date: 2026-06-26
source: ["https://www.bilibili.com/video/BV139bD6gEa8"]
status: 消化
---

# Pi使用笔记

## 快捷操作

+ Alt + V 粘贴图片
+ Ctrl + L 快速打开模型选择器
+ 输入`!`和`!!`都可以在在会话里运行bash命令，`!!`运行的命令不进入上下文
+ 非交互式运行使用`-p "Instruction"`后台执行

## 状态栏

最下面一行的状态栏，上下箭头表示整个session累计的输入输出token，R表示累计输入命中的缓存，CH是上一次对话的缓存命中率。需要注意的是↑ 和 R 是并列的两部分，只有新增部分算新 input，所以会看到R会比输入token大，这是因为缓存读没有算进输入去。

## 插入指令

在pi运行中插入指令，插入的指令有两种模式

+ steering：默认，表示引导agent的思考方向，在内层循环里插入进去
+ follow-up：通过按Alt + Enter实现，在一轮对话结束后执行该命令，可以按Alt + ↑ 把发出去的指令拿回来编辑

## 安装插件

可以通过命令

```bash
pi install npm:pi-web-access
```

来安装[插件](https://pi.dev/packages)，如果想要本地安装，可以加上参数`-l`，表示local