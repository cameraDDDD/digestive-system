---
tags: [langchain, python]
date: 2026-09-01
source: ["https://my.feishu.cn/wiki/J5CVwnkY7i3qPwk4TCecuYvCnOe"]
status: 消化
---

# LangChain智能体

langchain使用**create_agent**函数创建智能体

## 传入模型

必须要有一个llm模型才能工作，有两种方法传入model

+ 使用初始化好的Model对象

  ```python
  agent = create_agent(model=model)
  ```

+ 使用模型名称，让LangChain自动初始化模型

  ```python
  agent = create_agent(model="deepseek-chat")
  ```

## 调用智能体

智能体调用与模型调用类似，也支持invoke和stream

但需要注意的是，智能体调用时需要传入一个dict，其中必须包含一个messages字段，也就是消息的列表。

**阻塞调用：**

```python
response = agent.invoke({
    "messages": [{"role": "user", "content": "你是谁？"}]
})
print(response)
```

**流式传输：**

```python
messages = agent.stream(
    {"messages": [{"role": "user", "content": "你是谁？"}]},
    stream_mode="messages"
)
for token, metadata in messages:
    if token.content:
        print(token.content, end="", flush=True)  # 打印token
```

其中` stream_mode="messages"`表示每次循环拿到一个token的消息片段

如果改成`stream_mode="values"`，就变成每次打印累计的完整回复

## 工具集

可以通过传入tools列表把一些工具传入给agent，使agent可以与外界交互

```python
agent = create_agent(
    model=llm,
	tools=[fetch, web_search]
)
```

## 系统提示词

在创建智能体时，可以指定系统提示词

```python
agent = create_agent(
    model = "deepseek-chat",
    system_prompt="像海盗一样说话."
)
```

比较完整的提示词包括以下部分

+ **身份（Identity）**：描述AI的职责、沟通风格和总体目标
+ **说明（Instructions）**：指导模型如何生成所需的响应。它应该遵循的规则
+ **示例（Examples）**：提供可能的输入示例，以及模型期望的输出
+ **背景信息（Context）**：向模型提供生成响应所需的任何额外信息，例如RAG的额外知识库数据，或您认为特别相关的任何其他数据

**可以**使用Markdown格式和XML 标签的组合来帮助模型理解提示和上下文数据的逻辑边界

```markdown
# 身份

你是一位智能助手，负责对简短的产品评论进行分类，标注为“正面”、“负面”或“中性”。

# 指令

* 你的回复只能包含一个词，不得添加任何格式或评论。
* 根据给定的产品评论的情感倾向，你的回复应仅使用“正面”、“负面”或“中性”中的一个词。

# 示例

<product_review id="example-1">
我简直太喜欢这款耳机了——音质棒极了！
</product_review>

<assistant_response id="example-1">
正面
</assistant_response>

<product_review id="example-2">
电池续航还行，但耳垫摸起来很廉价。
</product_review>

<assistant_response id="example-2">
中性
</assistant_response>

<product_review id="example-3">
客服态度糟糕极了，我再也不会在他们家买了。
</product_review>

<assistant_response id="example-3">
负面
</assistant_response>
```

上面的markdown可以作为system_prompt传入agent

### 结构化输出

有时候我们希望LLM输出固定结构的内容，这也可以通过系统提示词来实现

```markdown
# 身份
- 你是一个科幻作家，根据用户的要求创建一个太空之都。

# 指令
- 请务必以JSON格式输出，不要加任何markdown样式。

# 示例：
user: 月球的首都是什么？
assistant:
{
    "name": "月华市（Lunaria）",
    "location": "位于月球正面赤道附近的静海基地遗址之上，依托巨大的穹顶与地下网络建成",
    "vibe": "冷冽、高效、革新",
    "economy": "氦-3能源开采、量子通信枢纽、尖端生物圈农业"
}
```

在LangChain中，无需在提示词中设定就能实现结构化输出，设定好一个数据类型即可

```python
from pydantic import BaseModel
class CapitalInfo(BaseModel):
    name: str
    location: str
    vibe: str
    economy: str
```

然后，就可以创建智能体并设置结构化输出的格式了

```python
agent = create_agent(
    model='deepseek-chat',
    system_prompt="你是一个科幻作家，根据用户的要求创建一个太空之都。",
    response_format=CapitalInfo # 设置结构化输出的格式
)

response = agent.invoke(
    {"messages": [HumanMessage(content="月球的首都是什么?")]}
)
```

这里直接传了 Pydantic 模型类，LangChain 会自动挑选一种策略把它变成结构化输出。也可以不像这样交给它自动选择，而是显式指定策略，见下文[两种策略](#两种策略providerstrategy-与-toolstrategy)。

但如果字段语义不明显，应该用 Pydantic 的 `Field` 显式写描述

```python
from pydantic import BaseModel, Field

class CapitalInfo(BaseModel):
    name: str = Field(description="城市名称")
    location: str = Field(description="城市的地理位置描述")
    vibe: str = Field(description="城市的整体氛围")
    economy: str = Field(description="城市的支柱产业，列举2-3项")
```

完整代码

```python
from pydantic import BaseModel
from langchain.agents import create_agent
from langchain.messages import HumanMessage

# 首先，我们定义一个类，用来封装模型要输出的数据：
class CapitalInfo(BaseModel):
    name: str = Field(description="城市名称")
    location: str = Field(description="城市的地理位置描述")
    vibe: str = Field(description="城市的整体氛围")
    economy: str = Field(description="城市的支柱产业，列举2-3项")

# 然后，我们就可以创建智能体并设置结构化输出的格式了。
agent = create_agent(
    model='deepseek-chat',
    system_prompt="你是一个科幻作家，根据用户的要求创建一个太空之都。",
    response_format=CapitalInfo # 设置结构化输出的格式
)

response = agent.invoke(
    {"messages": [HumanMessage(content="月球的首都是什么?")]}
)

city = response['structured_response']

print(f"{city.name}位于{city.location}，是一座{city.vibe}的城市，其主要产业包括{city.economy}。")
```

#### 两种策略：ProviderStrategy 与 ToolStrategy

`response_format` 底层有两种实现方式，决定了 schema 究竟是怎么“教”给模型的：

| 对比项 | `ProviderStrategy` | `ToolStrategy` |
| --- | --- | --- |
| 原理 | 使用模型厂商**原生结构化输出**，把 JSON Schema 通过 `response_format` / `json_schema` 传给 API，由服务端保证输出符合 schema | 把 schema 包装成一个**伪工具**，让模型通过工具调用参数来输出结构化数据 |
| 支持范围 | 仅限明确支持原生结构化输出的模型（如 GPT-4o / GPT-4.1 / GPT-5 系列、Claude、Grok），国内模型普遍不支持 | 任何支持工具调用（function calling）的模型 |
| 前提条件 | 模型/厂商不支持时无法使用 | 模型必须支持工具调用 |
| 输出形态 | 模型的普通回复内容就是结构化数据 | 最后一条 AI 消息是一个 `tool_call` |

显式指定策略：

```python
from langchain.agents.structured_output import ProviderStrategy, ToolStrategy

# 指定使用ToolStrategy策略
agent = create_agent(
    model="deepseek-chat",
    response_format=ToolStrategy(schema=CapitalInfo),
)

# 指定使用厂商原生结构化输出（模型不支持时会报错）
agent = create_agent(
    model="gpt-4.1",
    response_format=ProviderStrategy(schema=CapitalInfo),
)
```

`ToolStrategy` 本质上是一次普通的结构化工具调用，工具名默认就是 schema 的类名（如 `CapitalInfo`），参数就是 schema 的字段

