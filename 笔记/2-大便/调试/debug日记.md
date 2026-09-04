---
tags: [调试]
date: 2026-07-29
source: ""
status: 大便
---

# debug日记

## 2025-5-26

今天MySQL服务莫名其妙启动不了,删了服务和注册表然后重启重装服务就好了,可能是之前强制关机的原因

## 2025-9-26

无法使用java25新特性,打开 VS Code，按 Ctrl+Shift+P -> 输入并选择 “Java: Configure Java Runtime”,找一下,把release改成25(需要更新插件)

## 2026-8-3

问题：Claude Code使用第三方模型时无法使用WebFetch工具，简单来说就是无法拉取网页

原因：Claude Code会向claude.ai进行网站的安全校验

解决方案：在 ~/.claude/settings.json 中加入一行 "skipWebFetchPreflight": true

参考：https://zhuanlan.zhihu.com/p/2012819798686454483
