---
tags: [langchain]
date: 2026-10-16
source: []
status: 消化
---

# Langchain工具

在langchain中，所有工具均继承自BaseTool这一抽象基类

## 定义工具

智能体在工作时，需要将工具的名称，参数，作用传递给大模型，默认情况下这些信息的来源是：

+ 工具名称：函数名
+ 工具输入：函数入参
+ 工具作用：函数的注释

我们也可以通过在tool装饰器中加上参数来设置Tool的各项属性

```python
# 通过装饰器定义工具的名称和描述
@tool("square_root", description="Calculate the square root of a number")
def tool1(x: float) -> float:
    return x ** 0.5
```

要手动配置工具的入参则要复杂一些，需要借助于Pydantic来约束入参

```python
# 例如一个查询天气的tool
class WeatherInput(BaseModel):
    """查询天气的输入参数."""
    location: str = Field(description="City name or coordinates")
    units: Literal["celsius", "fahrenheit"] = Field(
        default="celsius",
        description="Temperature unit preference"
    )
    include_forecast: bool = Field(
        default=False,
        description="Include 5-day forecast"
    )
```

```python
@tool(args_schema = WeatherInput)
def get_weather(location: str, units: str = "celsius", include_forecast: bool = False) -> str:
```



这样，就可以给各个参数增加描述和约束了

## 预定义工具

LangChain中提供了很多预定义好的[工具](https://docs.langchain.com/oss/python/integrations/tools)，方便我们使用，以tavily为例

首先，在.env文件里配置tavily的api key

然后，安装langchain-tavily的依赖

```bash
uv add langchain-tavily
```

接下来，导入TavilySearch工具，就可以进行web搜索了

```python
# 使用tavily作为web搜索工具
from langchain_tavily import TavilySearch

# 初始化工具，并设置参数，具体参数设置参考官网
tool = TavilySearch(
    max_results=5,
    topic="general",
)
```

然后就可以把这个tool放进agent的tools列表了

### 优化

默认的TavilySearch工具的描述非常复杂，参数也很多，可能会额外占用上下文，如果仅需要query参数，可以将TavilySearch工具封装，然后将更简洁的工具暴露给agent，减少上下文占用

```python
# 使用tavily作为web搜索工具
tavily = TavilySearch(
    max_results=5,
    topic="general"
)

@tool
def web_search(query: str):
    """Search the web for information"""
    return tavily.invoke(query)
```

此外，默认情况下AI回答的结果不包含信息来源，这样回答的可信度就不高。我们可以自定义结构化输出，让AI在回答时包含信息来源。

```Python
from pydantic import BaseModel, Field

# Agent回答内容引用的网页信息
class Reference(BaseModel):
    title: str = Field(description="The title of the web page cited in the answer")
    url: str = Field(description="The url of the web page cited in the answer")

# Agent的回答内容
class AnswerInfo (BaseModel):
    answer: str = Field(description="The final answer for user")
    reference: list[Reference] = Field(description="The web pages cited in the answer")
    
# 创建智能体，使用预定义工具tavily
agent = create_agent(
    model="deepseek-chat",
    tools=[web_search],
    system_prompt="你是一个智能助手，你使用工具来解决用户问题。",
    response_format=AnswerInfo
)

# 调用agent
response = agent.invoke(
    {"messages": [HumanMessage(content="蒸蚌是什么梗？")]},
)

# 获取结构化输出
print(response['structured_response'])
```

## ToolRuntime

工具有时候需要一些**不能让模型来填**的信息，比如“当前登录用户是谁”。这类信息如果让模型填，它可能填错，用户也可能故意骗模型去查别人的数据。所以这类信息应该由**我们的代码**在启动 agent 时传进去，工具再通过 `ToolRuntime` 读取。

```python
from dataclasses import dataclass
from langchain.tools import tool, ToolRuntime

@dataclass
class UserContext:
    user_id: str = "GUEST_001"

@tool
def get_my_orders(runtime: ToolRuntime[UserContext]) -> str:
    """查询当前用户的订单"""
    user_id = runtime.context.user_id  # 用户 ID 来自我们的代码，不是模型填的
    return f"查询 {user_id} 的订单..."
```

调用时把 context 传进去：

```python
agent.invoke(
    {"messages": [{"role": "user", "content": "查我的订单"}]},
    context=UserContext(user_id="VIP_456"),
)
```

`ToolRuntime` 会自动注入到工具的 `runtime` 参数里，**不需要手动构造**。它里面主要有这几样东西：

| 属性 | 说明 |
| --- | --- |
| `runtime.state` | 当前图状态，主要是聊天记录 |
| `runtime.context` | 启动时传入的上下文对象 |
| `runtime.store` | 持久化存储，可以跨会话读写 |
| `runtime.stream_writer` | 流式输出自定义内容 |
| `runtime.config` | 当前执行的 `RunnableConfig` |
| `runtime.tool_call_id` | 本次工具调用的 ID |
| `runtime.tools` | agent 可用的所有工具列表 |

### state 与 context 的区别

最简单的区分方式：**state 会变，context 不变。**

**state** 就是 agent 运行时保存的数据，最主要的是到目前为止的聊天记录。每聊一句、每调一次工具，它都会多几条：

```python
{
    "messages": [
        HumanMessage("你好"),
        AIMessage("你好，有什么可以帮你？"),
        HumanMessage("现在几条消息了？"),
    ]
}
```

工具想看聊天记录，就从 state 里读：

```python
@tool
def get_message_count(runtime: ToolRuntime) -> str:
    """获取当前对话中的消息数量"""
    messages = runtime.state.get("messages", [])  # 注意是复数 messages
    return f"当前对话有 {len(messages)} 条消息"
```

**context** 是启动 agent 时传进去的固定信息，整个过程都不会变，比如用户身份、权限、租户 ID：

```python
@tool
def check_user_profile(runtime: ToolRuntime[UserContext]) -> str:
    """检查当前用户的权限"""
    if runtime.context.user_id == "GUEST_001":
        return "当前用户未登录，仅能执行公共查询。"
    return f"用户 {runtime.context.user_id} 已登录，具有高级权限。"
```

打个比方：**state 是团队桌上摊开的记事本**，记录聊到哪了、查到了什么，每走一步都会更新；**context 是工牌**，写着你是谁，全程不变。工具拿到的是那一刻记事本的**快照**。

### 什么时候需要 runtime

大多数工具其实用不到 `ToolRuntime`。像查天气、算数学这类工具，模型直接把参数传进来就够了：

```python
@tool
def get_weather(city: str) -> str:
    """查询天气"""
    return f"{city} 晴"
```

所以平时先写普通工具，遇到下面两种情况再加 `runtime` 参数：

+ 工具需要知道**当前用户是谁**、有什么权限 → 读 `runtime.context`
+ 工具需要看**前面聊过什么** → 读 `runtime.state`



