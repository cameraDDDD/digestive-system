---
tags: [langchain,python]
date: 2026-08-25
source: []
status: 消化
---

# LangChain初始化模型

有两种方式

## 使用init_chat_model函数

要使用这个函数，首先需安装要使用模型对应提供商的依赖，如`langchain-deepseek`

然后只需在参数里指定模型名称，langchain会根据模型名字自动设定base_url，并从环境变量中获取api_key

```python
model = init_chat_model(model="deepseek-chat")
```

对于langchain不支持的模型提供商，可以使用openai的依赖，自定义base_url来创建模型对象

```python
model = init_chat_model(
    model="qwen3.8-max",  # 模型名称
    model_provider="openai",  # 如果是Langchain不支持的模型，需要指定模型提供者（虽然用的是阿里，但是阿里兼容openai，所以这里用openai）
    base_url=base_url,
    api_key=api_key
)
```

此外，init_chat_model函数允许我们在初始化模型的时候调整参数

```python
model = init_chat_model(
    model="deepseek-chat",
    temperature=1.5
)
```

## 使用社区model类

init_chat_model函数只支持有限的模型， 而在langchain的社区，有许多Model类由社区提供，更丰富多样

```bash
uv add langchain-community 
```

安装好包后，可以引入对应的类，将它构造为对象，这一步将自动读取环境变量

```python
from langchain_community.chat_models.tongyi import ChatTongyi

model = ChatTongyi(
    model="qwen3.8-max"
)
```

