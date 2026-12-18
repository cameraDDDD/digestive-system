---
tags: [python]
date: 2026-11-02
source: ["deepseek"]
status: 消化
---

# dataclass注解

> from dataclasses import dataclass

## 一句话概括

`dataclasses.dataclass` 是一个**类装饰器**，它根据类中声明的**类型注解字段**自动生成 `__init__`、`__repr__`、`__eq__` 等样板代码，让你用写「结构体」的方式写类，而不用手写一堆重复方法。类似于Java的record。

Python 3.7 引入（PEP 557）。

## 解决什么问题

手写一个只装数据的类，噪音很大：

```python
class Point:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Point(x={self.x}, y={self.y})"

    def __eq__(self, other):
        if not isinstance(other, Point):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)
```

用 `dataclass`：

```python
from dataclasses import dataclass

@dataclass
class Point:
    x: int
    y: int
```

自动获得等价的 `__init__` / `__repr__` / `__eq__`。

## 基本用法

```python
from dataclasses import dataclass, field

@dataclass
class User:
    id: int
    name: str
    tags: list[str] = field(default_factory=list)   # 可变默认值必须用 factory
    active: bool = True                             # 有默认值的字段必须放在后面
```

注意点：

- **字段顺序**：有默认值的字段不能排在无默认值字段前面，否则 `TypeError`。
- **可变默认值**：`tags: list[str] = []` 会报 `ValueError`（避免所有实例共享同一个 list），必须用 `field(default_factory=list)`。
- **不只是类型检查**：注解本身不参与运行时校验，`Point("a", "b")` 照样能构造成功；`dataclass` 只是拿注解来确定「有哪些字段」以及顺序。

## 常用参数

`@dataclass(...)` 支持的开关：

| 参数 | 默认 | 作用 |
| :--- | :--- | :--- |
| `init` | `True` | 是否生成 `__init__` |
| `repr` | `True` | 是否生成 `__repr__` |
| `eq` | `True` | 是否生成 `__eq__`（按字段元组比较） |
| `order` | `False` | 生成 `<` `<=` `>` `>=` |
| `frozen` | `False` | 不可变，赋值抛 `FrozenInstanceError`；同时生成 `__hash__` |
| `unsafe_hash` | `None` | 强制生成 `__hash__` |
| `slots` | `False` | 3.10+，生成 `__slots__`，减少内存占用 |
| `kw_only` | `False` | 3.10+，所有字段变为 keyword-only |
| `match_args` | `True` | 3.10+，支持 `match` 语句位置模式匹配 |

典型组合：

```python
@dataclass(frozen=True, slots=True, order=True)
class Version:
    major: int
    minor: int
```

`frozen=True` 的实例可哈希，能作为 `dict` 的键、放进 `set`。

## field() 的用途

```python
from dataclasses import dataclass, field

@dataclass
class Item:
    name: str
    price: float = 0.0
    _cache: dict = field(default_factory=dict, repr=False, compare=False)
    id: int = field(default=0, init=False)   # 不进 __init__，自己维护
    secret: str = field(default="", metadata={"sensitive": True})
```

常用参数：`default`、`default_factory`、`init`、`repr`、`compare`、`hash`、`metadata`。

## 后初始化与后处理

```python
@dataclass
class Rectangle:
    width: float
    height: float
    area: float = field(init=False)

    def __post_init__(self):
        self.area = self.width * self.height
```

`__post_init__` 在生成的 `__init__` 末尾调用，用于派生字段、校验参数、类型转换。

## 继承

```python
@dataclass
class Base:
    a: int

@dataclass
class Child(Base):
    b: int = 0
```

字段按 **MRO 从父到子** 拼接，所以子类新增的带默认值字段不会破坏顺序。若父类字段有默认值、子类想加无默认值字段，需用 `kw_only=True` 或 `field(default=...)` 规避顺序限制。

## 与其它方案对比

| 方案 | 特点 | 适用场景 |
| :--- | :--- | :--- |
| `NamedTuple` | 不可变、可解包、本身是 tuple | 轻量只读记录、需要像元组一样使用 |
| `dataclass` | 可变/不可变皆可，行为可定制 | **默认首选**：数据载体、配置、DTO |
| `attrs` | 功能更强（校验器、转换器），第三方 | 需要复杂校验/转换 |
| `pydantic` | **运行时做类型校验与解析** | 外部输入（API/JSON/配置）边界 |
| 手写类 | 完全可控 | 逻辑复杂、非数据导向 |

关键区别：`dataclass` **不做运行时类型验证**，它只消除样板代码。需要在边界处校验外部数据，用 `pydantic` 更合适；内部传值用 `dataclass` 足够且更快。

## 心智模型

把 `dataclass` 当作「**带类型注解的自动 struct + 可选不可变 + 行为钩子**」，而不是「轻量 ORM / 校验器」。数据在程序内部流动时用它，数据从外部进入程序时用 `pydantic`，两者可以组合（内层 dataclass，外层 pydantic 做校验后转换）。