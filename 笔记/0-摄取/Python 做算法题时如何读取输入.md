---
tags: [python]
date: 2026-12-09
source: ["gpt1"]
status: 摄取
---

# Python 做算法题时如何读取输入

## `input()`

`input()` 每次读取一行，返回字符串，并去掉行末换行符。`split()` 不带参数时会按空白切分，连续空格和制表符也能处理；读数字时一般不需要先调用 `strip()`。

| 题目中的一行 | 读法 | 结果 |
| --- | --- | --- |
| `5` | `n = int(input())` | 一个整数 |
| `3 7` | `a, b = map(int, input().split())` | 两个整数 |
| `3 7 9` | `nums = list(map(int, input().split()))` | 整数列表 |
| `ab c` | `s = input()` | 保留空格的整行字符串 |
| `0101` | `row = list(input())` | `['0', '1', '0', '1']` |

`a, b = ...` 要求这一行恰好有两个数；`map(...)` 本身是惰性迭代器，需要下标访问或反复遍历时，用 `list(...)` 转成列表。

### 例：首行给出行列数，接下来每行是一行矩阵

输入：

```text
2 3
1 2 3
4 5 6
```

```python
n, m = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]
print(grid[1][2])  # 6：第二行第三列
```

如果题目给的是 `.#.` 这种没有空格的字符网格，用 `grid = [input() for _ in range(n)]` 即可，仍然能用 `grid[r][c]` 读取单个字符。只有需要原地修改字符时，才需要把每行转成 `list`。

## 3. 多组数据：看题目如何规定结束

### 首行明确给出组数 `T`

例如首行是 `T`，每组先给一个 `n`，下一行恰好有 `n` 个数，要求输出每组的和：

```python
t = int(input())
for _ in range(t):
    n = int(input())
    nums = list(map(int, input().split()))
    print(sum(nums))
```

这里 `t` 决定读几组，`n` 描述组内的数据长度。这个写法依赖题目保证 `n` 个数在同一行，不要把样例的排版误当成题目保证。

### 没有组数，每组一行，读到文件结束（EOF）

例如每行两个整数，逐行输出它们的和：

```python
import sys

for line in sys.stdin:
    a, b = map(int, line.split())
    print(a + b)
```

`for line in sys.stdin` 到 EOF 会自然停止。**空行不是 EOF**：只有题目允许忽略空行时，才加 `if not line.strip(): continue`。

### 遇到结束标记就停止

如果题目规定一行 `0 0` 表示结束，在处理这一组前判断：

```python
import sys

for line in sys.stdin:
    a, b = map(int, line.split())
    if (a, b) == (0, 0):
        break
    print(a + b)
```

不要把所有含 `0` 的行都当作结束；例如 `0 5` 仍然是一组有效数据。

## 4. 数据较大：区分「逐行读」和「整份按空白切分」

### 仍要保留行边界：`sys.stdin.readline()`

如果题目行结构明确，但要读很多行，可以用 `readline()` 减少逐行读取的开销。原来读取数字的写法基本不用改：

```python
import sys

readline = sys.stdin.readline
n = int(readline())
for _ in range(n):
    a, b = map(int, readline().split())
    print(a + b)
```

与 `input()` 不同，`readline()` 会保留行末换行符，到 EOF 时返回 `''`；而 `input()` 在 EOF 时会抛出 `EOFError`。读有意义的文本时，如果只想去掉换行，可用 `readline().removesuffix("\n")`（Python 3.9+），不要用 `strip()` 顺带删掉首尾空格。使用更旧的 Python 时，可用 `readline().rstrip("\n")`。

### 只关心字段顺序，数字可能跨行：`sys.stdin.buffer.read().split()`

例如题目只规定「先给出 `n`，随后给出 `n` 个整数」，这些数不一定在同一行：

```text
5
10 20
30 40 50
```

```python
import sys

values = map(int, sys.stdin.buffer.read().split())
n = next(values)
nums = [next(values) for _ in range(n)]
print(sum(nums))  # 150
```

`split()` 将整份输入按空白切成字节串，`int()` 可以直接转换，例如 `int(b"10")`。`next(values)` 每次取下一个整数，因此无论这些数怎样换行，都可以按题目提供的数量读取。

这种写法会丢掉行边界，并在内存中保存整份输入切出的字段；`map` 是惰性的，但前面的 `read().split()` 不是。如果输入很大、又不在乎行边界，可以改成逐行产生整数：

```python
import sys

values = (int(word) for line in sys.stdin.buffer for word in line.split())
n = next(values)
print(sum(next(values) for _ in range(n)))
```

这里按行读取，又不额外保存 `nums`，适合只要求求和等可以边读边算的题目。若题目是交互题，不要用 `read()` 等待 EOF，应按交互协议逐步读写。

## 5. 提交前怎么选

1. **平台已经传参？** 直接使用函数参数。
2. **行结构明确、数据不大？** 用 `input()`；行很多时可换 `sys.stdin.readline()`。
3. **组数未知？** 每组一行时，用 `for line in sys.stdin` 读到 EOF，或按题意遇到结束标记时 `break`。
4. **只关心数字顺序，且数字可能分散在多行？** 内存允许就整份切分，否则逐行产生整数，再用 `next()` 按题目的计数取值。

最常见的错误不是读得不够快，而是**一次读一行，却误以为一次读的是一整组数据**。先数清楚每组的字段，再决定按行还是按字段读。
