---
tags: [langchain, python]
date: 2026-09-01
source: ["https://my.feishu.cn/wiki/J5CVwnkY7i3qPwk4TCecuYvCnOe"]
status: 消化
---

# LangChain访问模型

LangChain提供了两个不同的函数来访问模型

+ invoke：阻塞式访问
+ stream：流式访问

## 方式一:invoke

invoke函数是阻塞式调用，需要等待模型生成全部结果才会返回，等待时间较长

```python
# 简单访问模型
response = model.invoke("你是谁？")
# 传入消息数组访问模型
response = model.invoke([
    {"role": "system", "content": "你扮演用户的儿子"},
    {"role": "user", "content": "你是谁？"}
])
```

## 方式二:stream

stream函数是流式调用，可以实时看到AI返回的一个个token

它返回一个迭代器

```python
stream = model.stream("你是谁？")
# 只有在发起遍历的时候才会向服务器发出请求
for chunk in stream:
    print(chunk.content, end="", flush=True)
```



