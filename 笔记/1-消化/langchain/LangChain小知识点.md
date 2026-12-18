---
tags: [langchain]
date: 2026-12-02
source: []
status: 消化
---

# LangChain 小知识点

## Runnable支持

为了实现更高层次的组件互操作性，LangChain引入了Runnable Interface为统一入口点，及所有可执行组件（如模型、Tool、Agent甚至Prompt）都实现了Runnable协议，可以使用

+ .invoke(input)-->单次调用

+ .stream(input)-->流式输出

