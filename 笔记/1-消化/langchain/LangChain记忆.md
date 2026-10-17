---
tags: [langchain]
date: 2026-10-16
source: []
status: 消化
---

# LangChain记忆

## 会话记忆

使用短期记忆保留agent的上下文

```python
# langchain提供的checkpointer的默认实现，基于内存存储
from langgraph.checkpoint.memory import InMemorySaver
```

创建智能体，设置checkpointer,也就是会话记忆

```python
from langchain.agents import create_agent

# 创建智能体时指定checkpointer，LangChain会自动帮我们管理历史会话记忆
agent = create_agent(
    "deepseek-chat",
    checkpointer=InMemorySaver()
)
```

发起调用时，需指定thread_id以定位会话

```python
from langchain.messages import HumanMessage

# 设定thread_id，作为会话标识
config = {"configurable": {"thread_id": "thread_1"}}

# 第一次调用，告知AI我的信息
response = agent.invoke(
    {"messages": [HumanMessage(content="你好，我叫虎哥，我最喜欢猫猫。")]},
    config # 调用时添加thread_id，区分不同会话
)

print(response)
```

使用相同的thread_id，就会被认定为是同一次对话