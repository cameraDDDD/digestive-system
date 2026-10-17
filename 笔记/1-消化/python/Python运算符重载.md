---
tags: [python]
date: 2026-09-10
source: ["deepseek"]
status: 消化
---

# Python 运算符重载

Python 允许自定义类通过实现**魔术方法**来重新定义运算符的行为。例如 `+` 默认只能用于数字和字符串，但通过实现 `__add__` 方法，可以让自定义类的对象也支持 `+` 运算。

运算符重载让自定义类型的使用体验接近内置类型，代码更直观、易读。

## 常用运算符对应的魔术方法

| 运算符 | 魔术方法 | 说明 |
| :--- | :--- | :--- |
| `+` | `__add__` | 加法 |
| `-` | `__sub__` | 减法 |
| `*` | `__mul__` | 乘法 |
| `/` | `__truediv__` | 真除法 |
| `//` | `__floordiv__` | 整除 |
| `%` | `__mod__` | 取模 |
| `**` | `__pow__` | 幂运算 |
| `-x` | `__neg__` | 一元取负 |
| `==` | `__eq__` | 相等比较 |
| `<` | `__lt__` | 小于 |
| `len(x)` | `__len__` | 长度 |
| `x[i]` | `__getitem__` | 索引访问 |
| `str(x)` | `__str__` | 字符串表示 |
| `x()` | `__call__` | 把实例当函数调用 |
| `in` | `__contains__` | 成员判断 |
| `+=` | `__iadd__` | 原地加法 |

## 例子 1：向量相加

```python
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __str__(self):
        return f"Vector({self.x}, {self.y})"


v1 = Vector(1, 2)
v2 = Vector(3, 4)
print(v1 + v2)  # 输出：Vector(4, 6)
```

## 例子 2：重载比较运算符实现自定义排序

```python
class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def __lt__(self, other):
        return self.score < other.score

    def __repr__(self):
        return f"{self.name}:{self.score}"


students = [Student("张三", 85), Student("李四", 92), Student("王五", 78)]
students.sort()  # 按成绩升序排列
print(students)  # 输出：[王五:78, 张三:85, 李四:92]
```

实现 `__lt__` 后，`sort()` 和 `sorted()` 即可直接对对象排序，无需传 `key` 参数。

## 例子 3：让对象支持 len() 和索引

```python
class Playlist:
    def __init__(self, songs):
        self.songs = songs

    def __len__(self):
        return len(self.songs)

    def __getitem__(self, i):
        return self.songs[i]


p = Playlist(["晴天", "七里香", "夜曲"])
print(len(p))     # 输出：3
print(p[1])       # 输出：七里香
for song in p:    # 支持 __getitem__ 后自动支持迭代
    print(song)
```

## 注意事项

- 重载运算符时应遵守直觉语义：`__add__` 应返回新对象而不是原地修改，原地操作应使用 `__iadd__`。
- 只重载 `__eq__` 而不重载 `__hash__` 时，实例会变为不可哈希（不能放进 set、不能作为 dict 的键）。
- 重载不应破坏交换律的预期：如果 `a + b` 和 `b + a` 语义不同，需要考虑是否真的该用运算符。
