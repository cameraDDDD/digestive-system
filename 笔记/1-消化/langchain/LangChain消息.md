---
tags: [langchain, python]
date: 2026-09-01
source: ["https://my.feishu.cn/wiki/J5CVwnkY7i3qPwk4TCecuYvCnOe"]
status: 消化
---

# LangChain消息

在LangChain中，发送给LLM的消息、LLM返回的消息都统一被封装为BaseMessage，它是Agent中基本的上下文单元

一条回车发出去的消息就是一个Message，Message可以包含图片和描述。

## 消息类型

可以看到，每个messages列表中有不同的role和content，其实就是BaseMessage对象，LangChain已经根据消息角色创建了对应BaseMessage的子类

+ SystemMessage：role是system，代表系统消息，用于设定模型角色和交互背景
+ HumanMessage：role是user，代表用户输入的消息
+ AIMessage：role是assistant，代表LLM生成的响应，包含：文本、工具调用、元数据
+ ToolMessage：role是tool，代表工具调用时产生的结果

可以用agent对象这样传递消息列表

```python
response = agent.invoke({
    "messages": [
        SystemMessage("请使用工具来获取天气信息。"),
        HumanMessage("你好，我是虎哥."),
        AIMessage("你好，虎哥，很高兴认识你."),
        HumanMessage("北京今天天气如何？")
    ]
})
```

在上面的例子中，字符串参数作为Message类的content字段被初始化，可以把这段messages传给模型，模型会返回一个新的AIMessage，然后可以把这个新message加入message列表

```python
messages.append(model.invoke(messages))
print(messages[-1].content) #打印模型回复
```

## 多模态消息

多模态消息可以在BaseMessage中填入消息块列表

```python
message = HumanMessage([
        {"type": "text", "text": "描述以下这张图片的内容."},
        {"type": "image", "url": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20241022/emyrja/dog_and_girl.jpeg"},
    ])
```

对于本地图片，要先将图片数据转换成base64字符串

```python
# 例如，有一个用户上传的文件，是字节格式img_bytes，我们先将其进行base64编码
img_b64 = base64.b64encode(img_bytes).decode("utf-8")

# 组织多模态消息
multimodal_question = HumanMessage(content=[
    {
        "type": "image",
        "base64": img_b64,
        "mime_type": "image/jpeg",
    },
    {"type": "text", "text": "给我讲讲图片中的城市"}
])
```





