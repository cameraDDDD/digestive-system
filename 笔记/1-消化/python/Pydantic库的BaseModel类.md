---
tags: [python]
date: 2026-09-10
source: ["deepseek"]
status: 消化
---

# Pydantic 库的 BaseModel 类

## Pydantic库简介

Pydantic 是一个基于 **Python 类型注解**的数据校验库。在数据进入程序（如解析 API 响应、读取配置文件）时自动完成校验和类型转换，把「运行时才能发现的脏数据」变成「定义时就约束好的干净数据」。

`BaseModel` 是 Pydantic 的核心类，继承它即可定义一个数据模型。

## 基本用法

```python
from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int
    email: str

user = User(name="张三", age=25, email="zhangsan@example.com")
print(user.name)          # 张三
print(user.age + 1)       # 26，age 是真正的 int 而不是字符串
```

### 自动校验

传入类型不符的数据会立即抛出 `ValidationError`：

```python
try:
    User(name="张三", age="不是数字", email="x")
except Exception as e:
    print(e)z
# 输出包含：Input should be a valid integer...
```

## 核心特性

### 自动类型转换

默认会把「看起来像」的值转成目标类型：

```python
user = User(name="张三", age="25", email="a@b.com")  # age 传字符串
print(user.age, type(user.age))  # 25 <class 'int'>，自动转成了 int
```

不想转换、要求严格类型时，用 **`strict` 模式**：

```python
from pydantic import StrictInt

class StrictUser(BaseModel):
    age: StrictInt  # 传 "25" 会直接报错
```

### 字段约束

```python
from pydantic import BaseModel, Field

class User(BaseModel):
    name: str = Field(min_length=2, max_length=20)   # 长度限制
    age: int = Field(ge=0, le=150)                   # 范围限制
    email: str = Field(pattern=r"^[\w.]+@[\w.]+\.\w+$")  # 正则校验
    bio: str | None = None                           # 可选字段，默认 None
```

### 序列化

```python
user = User(name="张三", age=25, email="a@b.com")

user.model_dump()       # {'name': '张三', 'age': 25, 'email': 'a@b.com', 'bio': None}
user.model_dump_json()  # '{"name":"张三",...}'（JSON 字符串）
```

### 反序列化

```python
data = {"name": "李四", "age": 30, "email": "lisi@example.com"}
user = User.model_validate(data)  # 从 dict 构建并校验
print(user)
```

### 嵌套模型

字段可以是另一个 BaseModel，数据会自动递归校验：

```python
class Address(BaseModel):
    city: str
    street: str

class User(BaseModel):
    name: str
    address: Address

user = User(name="张三", address={"city": "北京", "street": "中关村大街"})
print(user.address.city)  # 北京，dict 自动转成了 Address 对象
```

### 自定义校验器

```python
from pydantic import BaseModel, field_validator

class User(BaseModel):
    name: str
    age: int

    @field_validator("name")
    @classmethod
    def name_not_empty(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("name 不能为空")
        return v.strip()  # 返回值会替换原值
```

## 小结

`BaseModel` 的核心价值：**用类型注解声明约束，Pydantic 负责在边界处校验**。凡是「外部输入的数据」（HTTP 请求、数据库记录、用户上传文件、LLM 输出）都适合先过一层 BaseModel，后续代码就能放心假设数据是干净的。
