---
tags: [langchain]
date: 2026-10-16
source: []
status: 消化
---

# Langchain工具

## 定义工具

智能体在工作时，需要将工具的名称，参数，作用传递给大模型，默认情况下这些信息的来源是：

+ 工具名称：函数名
+ 工具输入：函数入参
+ 工具作用：函数的注释

我们也可以通过在tool装饰器中加上参数来覆盖上述信息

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
