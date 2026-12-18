---
tags: [python]
date: 2026-11-06
source: ["claude", "deepseek"]
status: 消化
---

# python类型注解

## 一句话概括

类型注解（type hints）是给变量、参数、返回值标注「期望类型」的语法。Python 解释器运行时**不检查**这些注解，它们主要给静态检查器（mypy / pyright）、IDE 补全和框架（Pydantic / FastAPI / dataclass）使用。

```python
def greet(name: str, times: int = 1) -> str:
    return f"hello {name}\n" * times
```

## 基本语法

### 变量、参数、返回值

```python
age: int = 18                 # 变量注解
names: list[str] = []         # 容器注解
count: int                    # 只声明不赋值也合法

def add(a: int, b: int) -> int:
    return a + b

def log(msg: str) -> None:    # 无返回值写 None
    print(msg)
```

### 运行时不检查

```python
add("1", "2")   # 照样运行，返回 "12"；只有 mypy/pyright 会报错
```

注解存在 `__annotations__` 里，可以读取：

```python
add.__annotations__
# {'a': <class 'int'>, 'b': <class 'int'>, 'return': <class 'int'>}
```

推荐用 `typing.get_type_hints(add)` 读取，它会解析字符串形式的注解。

## 内置类型与容器

Python 3.9 起可以直接用内置类型做泛型，不必再从 `typing` 导入 `List`、`Dict`：

| 写法（3.9+） | 旧写法 | 含义 |
| :--- | :--- | :--- |
| `list[int]` | `List[int]` | 元素为 int 的列表 |
| `dict[str, int]` | `Dict[str, int]` | 键 str、值 int 的字典 |
| `set[str]` | `Set[str]` | 集合 |
| `tuple[int, str]` | `Tuple[int, str]` | 固定长度：第一个 int，第二个 str |
| `tuple[int, ...]` | `Tuple[int, ...]` | 任意长度，元素都是 int |
| `type[User]` | `Type[User]` | User 类本身（而不是实例） |

## 3. 联合类型与可选值

```python
def parse(x: int | str) -> int: ...       # 3.10+，PEP 604
def find(id: int) -> User | None: ...     # 可能返回 None
```

旧写法：`Union[int, str]`、`Optional[User]`。`Optional[X]` 就是 `X | None`，**不表示参数可以省略**，参数能不能省略只看有没有默认值。

## typing 模块常用工具

| 工具 | 用途 |
| :--- | :--- |
| `Any` | 任意类型，关闭检查，尽量少用 |
| `object` | 任意类型，但使用前必须先收窄，比 `Any` 安全 |
| `Literal["a", "b"]` | 只允许几个具体值，见 4.5 |
| `Final` | 常量，不能被重新赋值 |
| `ClassVar[int]` | 类变量，而非实例变量 |
| `Callable[[int, str], bool]` | 可调用对象：参数 (int, str)，返回 bool |
| `TypedDict` | 给字典的每个键标注类型 |
| `NamedTuple` | 带类型的具名元组 |
| `Protocol` | 结构化子类型（鸭子类型） |
| `TypeVar` / `Generic` | 泛型 |
| `Self` | 返回当前类的实例（3.11+） |
| `Never` / `NoReturn` | 函数永不正常返回（总是抛异常或死循环） |
| `Annotated[int, ...]` | 在类型上附加元数据，供框架读取 |

### Callable

```python
from collections.abc import Callable

def apply(f: Callable[[int], int], x: int) -> int:
    return f(x)

Handler = Callable[..., None]   # 参数任意，返回 None
```

### TypedDict

```python
from typing import TypedDict, NotRequired

class Movie(TypedDict):
    title: str
    year: int
    rating: NotRequired[float]   # 可缺省的键（3.11+）

m: Movie = {"title": "Up", "year": 2009}
```

### Protocol：不继承也能匹配

```python
from typing import Protocol

class Closeable(Protocol):
    def close(self) -> None: ...

class File:
    def close(self) -> None: print("closed")

def shutdown(x: Closeable) -> None:
    x.close()

shutdown(File())   # OK：File 有 close 方法，无需继承 Closeable
```

### Annotated：给框架附加信息

```python
from typing import Annotated
from fastapi import Query

def search(q: Annotated[str, Query(max_length=50)]): ...
```

对静态检查器来说，`Annotated[str, ...]` 就是 `str`；后面的元数据由框架在运行时读取。

### Literal：限定具体取值

`Literal` 把约束从「是什么类型」收紧到「只能是哪几个值」，适合模式参数、配置项这类字符串常量。

```python
from typing import Literal

SortOrder = Literal["asc", "desc"]

def sort_items(items: list[int], order: SortOrder = "asc") -> list[int]:
    return sorted(items, reverse=(order == "desc"))

sort_items([3, 1], "desc")   # OK
sort_items([3, 1], "dsec")   # 检查器报错：拼写错误
```

**赋值方向**：`Literal["asc"]` 是 `str` 的子类型，所以字面量能传给 `str` 参数；反过来，类型为 `str` 的变量不能传给 `Literal[...]` 参数。

**允许的值**：int、bool、str、bytes、None、枚举成员。不允许 float、列表、字典、变量和表达式（如 `Literal[x]`、`Literal[f"p_{x}"]`）。

**典型搭配**：

- 与 `@overload` 配合，让返回类型随参数取值变化（例子见第 11 节）。
- 用在 `TypedDict` 字段上，约束 JSON 消息或配置里的 `type` 字段。
- Pydantic / FastAPI 会解析 `Literal`，生成 `enum` 校验规则，非法值返回 422。这是少数在运行时真正检查 Literal 的场景。

**运行时**：原生 Python 不做任何检查。可以用 `get_args(SortOrder)` 得到 `('asc', 'desc')`，但 `isinstance("asc", SortOrder)` 会报 TypeError。

**Literal 还是 Enum**：

| 维度 | `Literal` | `Enum` |
| :--- | :--- | :--- |
| 值的形态 | 普通字符串/整数，直接对应 JSON | 需要定义类，序列化要取 `.value` |
| 运行时校验 | 无（除非框架解析） | 有，`isinstance` 可用 |
| 列出所有成员 | `get_args()` | 直接遍历 |
| 适用场景 | 给参数加取值白名单、对齐外部协议 | 有领域语义、需要方法或运行时断言 |

**注意**：

- `Literal[True]` 和 `Literal[1]` 在检查器里是不同类型，虽然运行时 `True == 1`。
- `LiteralString`（PEP 675）是另一个东西，表示「任意由字面量构成的字符串」，用于防 SQL 注入。
- `Literal` 需要 3.8+。

## 泛型

###  新语法（PEP 695）

```python
def first[T](items: list[T]) -> T:
    return items[0]

class Box[T]:
    def __init__(self, value: T) -> None:
        self.value = value

    def get(self) -> T:
        return self.value

type Pair[T] = tuple[T, T]       # 类型别名
```

带约束：

```python
def biggest[T: (int, float)](a: T, b: T) -> T: ...   # T 只能是 int 或 float
def show[T: Sized](x: T) -> T: ...                   # T 必须是 Sized 的子类型（上界）
```

### 旧语法（3.11 及以前）

```python
from typing import TypeVar, Generic

T = TypeVar("T")

def first(items: list[T]) -> T:
    return items[0]

class Box(Generic[T]):
    def __init__(self, value: T) -> None:
        self.value = value
```

`first([1, 2])` 推导出 `int`，`first(["a"])` 推导出 `str`。泛型的作用是让输入和输出类型保持关联，用 `Any` 会丢失这种关联。

## 类型别名

```python
type UserId = int                    # 3.12+
UserId: TypeAlias = int              # 3.10+
UserId = int                         # 最简单的写法
```

别名和原类型完全等价。如果想让检查器把它当成**不同的类型**，用 `NewType`：

```python
from typing import NewType

UserId = NewType("UserId", int)
OrderId = NewType("OrderId", int)

def get_user(uid: UserId) -> None: ...

get_user(OrderId(5))   # mypy 报错：OrderId 不是 UserId
get_user(5)            # 也报错，需要写 UserId(5)
```

## 类型收窄

检查器会根据 `isinstance`、`is None`、`==` 等判断，在分支内缩小变量的类型：

```python
def length(x: str | list[int] | None) -> int:
    if x is None:
        return 0
    if isinstance(x, str):
        return len(x)        # 这里 x: str
    return sum(x)            # 这里 x: list[int]
```

自定义收窄函数：

```python
from typing import TypeIs   # 3.13+；旧版本用 TypeGuard

def is_str_list(v: list[object]) -> TypeIs[list[str]]:
    return all(isinstance(i, str) for i in v)
```

调试时可以用 `reveal_type(x)` 让检查器输出推导出的类型（3.11+ 可从 `typing` 导入，运行时也会打印）。

## 类和方法中的注解

```python
from typing import Self, ClassVar

class Node:
    count: ClassVar[int] = 0          # 类变量
    name: str                         # 实例变量声明

    def __init__(self, name: str) -> None:
        self.name = name

    def copy(self) -> Self:           # 子类调用时返回子类类型
        return type(self)(self.name)

    def link(self, other: "Node") -> None:   # 引用尚未定义完的类，用字符串
        ...
```

`self` 和 `cls` 一般不用标注。

##  前向引用与延迟求值

类在定义体内引用自己时，名字还不存在，传统做法是写成字符串 `"Node"`。也可以在文件开头加：

```python
from __future__ import annotations
```

这样所有注解都按字符串保存，不在定义时求值。Python 3.14 起（PEP 649 / PEP 749）注解默认延迟求值，不加这行也能直接引用后面才定义的名字。

## 函数参数的进阶写法

```python
def f(*args: int, **kwargs: str) -> None:
    # args: tuple[int, ...]，kwargs: dict[str, str]
    ...
```

`*args: int` 标的是**每个元素**的类型，不是整个元组的类型。

装饰器需要保留被装饰函数的签名时，用 `ParamSpec`：

```python
from collections.abc import Callable

def logged[**P, R](func: Callable[P, R]) -> Callable[P, R]:
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        print("calling", func.__name__)
        return func(*args, **kwargs)
    return wrapper
```

## 重载

参数类型不同、返回类型也随之不同时，用 `@overload` 描述每种情况：

```python
from typing import overload

@overload
def double(x: int) -> int: ...
@overload
def double(x: str) -> str: ...

def double(x: int | str) -> int | str:
    return x * 2
```

与 `Literal` 配合，可以按参数的取值区分返回类型：

```python
from typing import Literal, overload

@overload
def fetch(key: str, raw: Literal[True]) -> bytes: ...
@overload
def fetch(key: str, raw: Literal[False] = False) -> str: ...

def fetch(key: str, raw: bool = False) -> str | bytes: ...

fetch("k", raw=True)   # bytes
fetch("k")             # str
```

如果只写 `raw: bool`，返回类型只能推导为 `str | bytes`。

带 `@overload` 的签名只给检查器看，最后那个不带装饰器的才是真正的实现。

## 静态检查工具

| 工具 | 说明 |
| :--- | :--- |
| mypy | 官方背景最强的检查器，`pip install mypy`，`mypy src/` |
| pyright | 微软出品，速度快，VS Code 的 Pylance 基于它 |
| PyCharm | 内置检查 |
| ty / pyrefly | 新一代 Rust 编写的检查器（分别来自 Astral 和 Meta） |

mypy 常用选项：`--strict`（开启全部严格检查）、`--ignore-missing-imports`（忽略无类型信息的第三方库）。单行忽略写 `# type: ignore`。

第三方库没有自带类型时，可以安装对应的存根包，例如 `pip install types-requests`。

## 易踩的坑

1. **注解不等于校验**。运行时传错类型不会报错，需要校验就用 Pydantic 或手动检查。
2. **可变默认值**：`def f(x: list[int] = [])` 的类型没问题，但默认列表会被多次调用共享，应写 `x: list[int] | None = None`。
3. **`list[int]` 不能赋给 `list[float]`**。list 是可变容器，属于不变（invariant）。只读场景改用 `Sequence[float]`，它是协变的。
4. **参数类型尽量宽、返回类型尽量窄**。参数写 `Iterable[str]`、`Mapping[str, int]`，返回值写具体的 `list[str]`、`dict[str, int]`。
5. **`Any` 会传染**。一个值是 `Any`，由它算出的值也都是 `Any`，检查器对这一整条链都不再报错。
6. **`isinstance(x, list[int])` 会报 TypeError**。带参数的泛型不能用于运行时类型判断，只能写 `isinstance(x, list)`。
7. **版本差异**：`list[int]` 需要 3.9+，`X | Y` 需要 3.10+，`Self` 需要 3.11+，`def f[T]` 和 `type` 语句需要 3.12+。旧版本可以从 `typing_extensions` 导入新特性。

## 相关 PEP

- **PEP 484**：类型注解的基础规范
- **PEP 526**：变量注解语法
- **PEP 544**：Protocol
- **PEP 586**：Literal
- **PEP 585**：内置容器泛型 `list[int]`
- **PEP 604**：`X | Y` 联合语法
- **PEP 612**：ParamSpec
- **PEP 673**：Self
- **PEP 675**：LiteralString
- **PEP 695**：新泛型语法与 `type` 语句
- **PEP 742**：TypeIs
- **PEP 649 / 749**：注解延迟求值
