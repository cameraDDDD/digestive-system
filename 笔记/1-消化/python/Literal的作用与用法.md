---
tags: [python]
date: 2026-11-01
source: ["deepseek"]
status: 消化
---

# Literal 的作用与用法

> from typing import Literal

## 一句话概括

`typing.Literal` 用来在类型注解中声明「这个参数/变量只允许是某几个**具体的字面量值**」，把约束从「类型层面」收紧到「取值层面」。它是静态检查器（mypy / pyright / PyCharm）能读懂的信息，运行时基本不产生任何校验。

```python
from typing import Literal

def open_file(mode: Literal["r", "w", "a"]) -> None: ...
```

## 为什么需要它

传统注解只能表达「是什么类型」：

```python
def set_mode(mode: str) -> None:
    # mode 可以是任意字符串，拼错了也只有运行时才发现
    ...
```

`str` 太宽，`Enum` 又太重（需要导入、写 `Mode.READ`），于是有了中间态：**用字面量本身当类型**。

```python
def set_mode(mode: Literal["read", "write"]) -> None: ...

set_mode("read")    # OK
set_mode("raed")    # mypy: Argument 1 has incompatible type "Literal['raed']"; expected "Literal['read', 'write']"
set_mode(name)      # name: str 时报错：str 不等于任何一个字面量
```

注意最后一行：**`str` 不能赋值给 `Literal[...]`**。反过来可以——`Literal["read"]` 是 `str` 的子类型，所以 `Literal` 值能传给 `str` 参数。这个方向性是理解 Literal 的关键：它是收窄（narrowing），不是改名。

## 支持的字面量种类

合法参数只有「不可变的、可以写成字面量的值」：

| 类别 | 示例 |
| :--- | :--- |
| 整数 | `Literal[1, 2, 3]` |
| 布尔 | `Literal[True]` |
| 字符串 | `Literal["r", "w"]` |
| 字节串 | `Literal[b"r"]` |
| `None` | `Literal[None]` |
| 枚举成员 | `Literal[Color.RED]`（PEP 586 允许） |

不支持：列表、字典、任意变量、`float`（`Literal[1.5]` 非法，因为浮点字面量语义不稳定）。

## 常见用法

### 字符串模式参数（最经典）

```python
from typing import Literal

SortOrder = Literal["asc", "desc"]

def sort_items(items: list[int], order: SortOrder = "asc") -> list[int]:
    return sorted(items, reverse=(order == "desc"))
```

给类型起别名是为了复用，也让 IDE 补全更友好。

### 与重载配合，让返回值类型随参数变化

这是 Literal 最有价值的场景之一，`typing.overload` 单靠 `str` 做不到精确推导：

```python
from typing import Literal, overload

@overload
def fetch(key: str, raw: Literal[True]) -> bytes: ...
@overload
def fetch(key: str, raw: Literal[False] = False) -> str: ...

def fetch(key: str, raw: bool = False) -> str | bytes:
    data = _get(key)
    return data if raw else data.decode()

a = fetch("k", raw=True)   # a: bytes
b = fetch("k", raw=False)  # b: str
c = fetch("k")             # c: str
```

对比：如果签名写成 `raw: bool`，返回值只能推导成 `str | bytes`，调用方还得手动断言类型。

### 与 TypedDict / 结构化数据配合

```python
from typing import Literal, TypedDict

class Event(TypedDict):
    type: Literal["click", "keypress"]
    payload: str
```

`TypedDict` 的某个字段若取值有限，用 Literal 能挡住拼写错误；这在解析 JSON 配置、消息队列协议时非常实用。

### 在框架中做「取值枚举」

FastAPI / Pydantic 会读取 Literal 自动生成校验规则和 OpenAPI 枚举：

```python
from fastapi import FastAPI
from typing import Literal
from pydantic import BaseModel

class Req(BaseModel):
    order: Literal["asc", "desc"] = "asc"

app = FastAPI()

@app.post("/items")
def list_items(req: Req):
    ...
```

生成的 JSON Schema 会把 `order` 限制为 `enum: ["asc", "desc"]`，非法值直接返回 422。这里 Literal 是**运行时可用的**，因为 Pydantic 主动解析了注解——这是少数「真的会检查」的场景。

### 与 `@final` 类属性、常量搭配

```python
from typing import Final, Literal

VERSION: Final = "1.0"
Suffix = Literal["", VERSION]  # 允许，Final 常量的值是已知字面量
```

反过来，普通变量不能出现在 Literal 里：`x = "a"; Literal[x]` 静态检查器会报错（运行时倒是能构造出来，但无意义）。

## 运行时行为：几乎什么都不做

`Literal` 在运行时只是 `typing` 的一个特殊对象，能查询但不能执行检查：

```python
from typing import Literal, get_args, get_origin

T = Literal["a", "b"]
get_args(T)          # ('a', 'b')
get_origin(T)        # typing.Literal

isinstance("a", T)   # TypeError: Subscripted generics cannot be used with class and instance checks
```

所以：

- **静态检查器**（mypy、pyright、pyre、PyCharm）负责发现错误；
- **框架**（Pydantic、FastAPI、attrs）如果主动解析注解，会有运行时校验；
- **原生 Python 函数**不会因为你标了 `Literal` 就去检查参数，传错值照样跑。

如果需要运行时强制，用 `enum.Enum` 或者手动校验 / `assert mode in ("a", "b")`。

## 类型收窄（narrowing）

`if` 分支里比较字面量能收窄联合类型：

```python
from typing import Literal, Union

def handle(kind: Literal["a", "b", "c"]) -> None:
    if kind == "a":
        reveal_type(kind)  # Literal['a']
    else:
        reveal_type(kind)  # Literal['b', 'c']
```

配合 `assert`、`match` 也能收窄（`match` 对 Literal 支持较好，可用于穷尽性检查）：

```python
match kind:
    case "a":
        ...
    case "b" | "c":
        ...
```

## Literal 与 Enum 怎么选

| 维度 | `Literal` | `Enum` |
| :--- | :--- | :--- |
| 依赖 | 只是注解，值就是普通字符串/整数 | 需要定义类、导入成员 |
| 运行时校验 | 无（除非框架解析） | 天然可靠，`isinstance` 可用 |
| 序列化 | 直接就是 JSON 原生值 | 需要 `.value` 或配置编码器 |
| 可迭代成员 | 需要 `get_args()` | 直接遍历 |
| 语义 | 「就这几个值」 | 「这是同一个领域概念的一组枚举」 |
| 类型收窄 | 好 | 好 |

经验法则：

- 值是**协议/配置里的字符串常量**、要和外部 JSON 对齐 → `Literal`
- 值有**领域语义、需要方法、需要被序列化系统识别**、需要在运行时断言 → `Enum`
- 只是给一个函数参数加限定、又不想引入额外类型 → `Literal`

两者也能混用：`Literal[Color.RED]` 或 `Color | Literal["auto"]`。

## 易踩的坑

1. **`Literal` 不等于校验**。很多人以为标了就安全，实际运行时没有任何检查。
2. **`Literal["a"]` 与 `Literal["a", "b"]` 不互换**。把参数类型写成前者后，后者不满足；反过来可以赋值（子类型）。
3. **`Literal` 里的值必须「同一类型同质」**？规范允许混合（`Literal[1, "1"]`），但可读性差，检查器行为也不一致，建议同类值放一起。
4. **`bool` 是 `int` 的子类**，`Literal[True]` 和 `Literal[1]` 在类型系统里不等价，静态检查器会区分（运行时 `True == 1`，容易踩）。
5. **Python 版本**：`typing.Literal` 从 3.8 才有，3.7 及更早需要 `typing_extensions`。写库兼容旧版本时：

   ```python
   import sys
   if sys.version_info >= (3, 8):
       from typing import Literal
   else:
       from typing_extensions import Literal
   ```

6. **不能在 Literal 里用表达式或变量**，只能是字面量本身。
7. **别把 `Literal` 用在需要动态拼接的场景**，例如 `Literal[f"prefix_{x}"]` 不合法；真要动态约束，靠运行时校验。
8. **和 `LiteralString` 区分**：`LiteralString`（PEP 675）表示「任意字符串字面量」，用于防 SQL 注入这类场景；`Literal["a","b"]` 表示「就是这两个值」。名字像，用途完全不同。

## 相关 PEP 与延伸

- **PEP 586** —— 定义 `Literal`
- **PEP 675** —— `LiteralString`
- **PEP 604** —— `X | Y` 语法，配合 Literal 写联合更简洁：`Literal["a"] | Literal["b"]`（等价于 `Literal["a", "b"]`）
- `get_args()` / `get_origin()` —— 反射读取 Literal 的取值，写校验装饰器或文档生成器时常用

## 小结

- `Literal` 把「取值范围」写进类型注解，让静态检查器替你拦下拼写错误和非法取值。
- 它**不产生运行时校验**，除非框架（Pydantic/FastAPI 等）主动解析。
- 最佳拍档是 `@overload`（让返回值随字面量参数变化）、`TypedDict`（约束数据字段）、配置/协议字符串参数。
- 需要运行时可靠 + 领域语义时，选 `Enum`；只是给字符串参数加白名单时，`Literal` 更轻。