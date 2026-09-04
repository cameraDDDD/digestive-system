---
tags: [C语言]
date: 2026-07-29
source: ""
status: 大便
---

# STL

## 队列

[TOC]



在 C++ 中，`queue` 是一个容器适配器，用于实现先进先出（FIFO, First In First Out）队列。它位于标准模板库（STL）中，需要包含头文件 `<queue>`。

以下是 `queue` 的关键特性、方法以及用法的详细介绍。

------

### **1. 引入头文件**

要使用 `queue`，需要在代码中包含：

```

#include <queue>
```

------

### **2. 基本语法**

`queue` 是一个模板类，可以存储任何支持拷贝和赋值操作的数据类型。例如：

```

std::queue<int> q;  // 定义一个存储 int 类型的队列
```

------

### **3. 常用成员函数**

`queue` 提供了一些操作队列的方法：

| 方法          | 功能描述                                 |
| ------------- | ---------------------------------------- |
| `q.push(val)` | 在队列尾部添加元素                       |
| `q.pop()`     | 移除队列头部的元素（不返回被移除的元素） |
| `q.front()`   | 返回队列头部的元素                       |
| `q.back()`    | 返回队列尾部的元素                       |
| `q.empty()`   | 检查队列是否为空，若为空返回 `true`      |
| `q.size()`    | 返回队列中元素的数量                     |

------

### **4. 示例代码**

以下是一个完整的示例，展示如何使用 `queue`：

```c++
#include <iostream>
#include <queue>

int main() {
    std::queue<int> q;

    // 向队列中添加元素
    q.push(10);
    q.push(20);
    q.push(30);

    // 输出队列的大小
    std::cout << "Queue size: " << q.size() << std::endl;

    // 查看队列头部和尾部的元素
    std::cout << "Front element: " << q.front() << std::endl; // 10
    std::cout << "Back element: " << q.back() << std::endl;   // 30

    // 移除队列的元素并显示
    while (!q.empty()) {
        std::cout << "Removing element: " << q.front() << std::endl;
        q.pop();
    }

    return 0;
}
```

运行结果：

```
Queue size: 3
Front element: 10
Back element: 30
Removing element: 10
Removing element: 20
Removing element: 30
```

------

### **5. 注意事项**

+ `queue` 只支持从队首移除元素（`pop`），无法直接访问或修改中间的元素。
+ 若调用 `front()` 或 `pop()` 时队列为空，会导致未定义行为（Undefined Behavior），所以在操作前应检查队列是否为空（使用 `empty()`）。

------

### **6. 自定义类型支持**

如果队列中存储的是用户定义的类型（例如结构体或类），需要提供适当的拷贝和赋值操作。例如：

```c++
cpp复制编辑#include <iostream>
#include <queue>
#include <string>

struct Person {
    std::string name;
    int age;
};

int main() {
    std::queue<Person> q;

    // 添加自定义类型的元素
    q.push({"Alice", 25});
    q.push({"Bob", 30});

    // 访问队首元素
    while (!q.empty()) {
        Person p = q.front();
        std::cout << "Name: " << p.name << ", Age: " << p.age << std::endl;
        q.pop();
    }

    return 0;
}
```

------

### **7. 与 `std::priority_queue` 的区别**

+ `std::queue` 是普通的 FIFO 队列。
+ `std::priority_queue` 是优先队列，按优先级顺序（默认最大值优先）处理元素。

如果需要优先队列，可使用 `<queue>` 中的 `priority_queue`，但两者用法略有不同。



## 栈

在 C++ 中，`stack` 是一个容器适配器，用于实现后进先出（LIFO, Last In First Out）的数据结构。它位于标准模板库（STL）中，同样需要包含头文件 `<stack>`。

以下是对 `stack` 的功能、方法和用法的详细介绍。

------

### **1. 引入头文件**

要使用 `stack`，需要在代码中包含：

```
cpp


复制编辑
#include <stack>
```

------

### **2. 基本语法**

`stack` 是一个模板类，可以存储任何支持拷贝和赋值操作的数据类型。例如：

```
cpp


复制编辑
std::stack<int> s;  // 定义一个存储 int 类型的栈
```

------

### **3. 常用成员函数**

`stack` 提供了一些操作栈的方法：

| 方法          | 功能描述                             |
| ------------- | ------------------------------------ |
| `s.push(val)` | 将元素压入栈顶                       |
| `s.pop()`     | 移除栈顶的元素（不返回被移除的元素） |
| `s.top()`     | 返回栈顶的元素                       |
| `s.empty()`   | 检查栈是否为空，若为空返回 `true`    |
| `s.size()`    | 返回栈中元素的数量                   |

------

### **4. 示例代码**

以下是一个完整的示例，展示如何使用 `stack`：

```
#include <iostream>
#include <stack>

int main() {
    std::stack<int> s;

    // 向栈中添加元素
    s.push(10);
    s.push(20);
    s.push(30);

    // 输出栈的大小
    std::cout << "Stack size: " << s.size() << std::endl;

    // 查看栈顶的元素
    std::cout << "Top element: " << s.top() << std::endl; // 30

    // 移除栈的元素并显示
    while (!s.empty()) {
        std::cout << "Popping element: " << s.top() << std::endl;
        s.pop();
    }

    return 0;
}
```

运行结果：

```
Stack size: 3
Top element: 30
Popping element: 30
Popping element: 20
Popping element: 10
```

------

### **5. 注意事项**

+ `stack` 只支持从栈顶操作元素（`push` 和 `pop`），无法直接访问或修改中间的元素。
+ 若调用 `top()` 或 `pop()` 时栈为空，会导致未定义行为（Undefined Behavior），所以在操作前应检查栈是否为空（使用 `empty()`）。

------

### **6. 自定义类型支持**

如果栈中存储的是用户定义的类型（如结构体或类），同样需要提供拷贝和赋值操作。例如：

```
#include <iostream>
#include <stack>
#include <string>

struct Person {
    std::string name;
    int age;
};

int main() {
    std::stack<Person> s;

    // 添加自定义类型的元素
    s.push({"Alice", 25});
    s.push({"Bob", 30});

    // 访问栈顶元素
    while (!s.empty()) {
        Person p = s.top();
        std::cout << "Name: " << p.name << ", Age: " << p.age << std::endl;
        s.pop();
    }

    return 0;
}
```

运行结果：

```
Name: Bob, Age: 30
Name: Alice, Age: 25
```

------

### **7. 栈的底层实现**

`stack` 是一个容器适配器，默认使用 `std::deque` 作为底层容器，但也可以指定其他容器（如 `std::vector` 或 `std::list`）来实现栈。例如：

```cpp

std::stack<int, std::vector<int>> s; // 使用 std::vector 作为底层容器
```

------

### **8. 常见应用场景**

`stack` 常用于以下场景：

1. **括号匹配问题**（如有效括号判断）： 利用栈特性，检查括号的开闭是否匹配。
2. **逆序操作**： 将元素压入栈后依次弹出，实现逆序。
3. **深度优先搜索（DFS）**： 使用栈代替递归实现 DFS 算法。

------

### **9. 示例：括号匹配问题**

以下是一个用栈解决括号匹配问题的例子：

```c++
#include <iostream>
#include <stack>
#include <string>

bool isValid(const std::string& s) {
    std::stack<char> st;
    for (char c : s) {
        if (c == '(' || c == '{' || c == '[') {
            st.push(c);
        } else {
            if (st.empty()) return false;
            if ((c == ')' && st.top() != '(') ||
                (c == '}' && st.top() != '{') ||
                (c == ']' && st.top() != '[')) {
                return false;
            }
            st.pop();
        }
    }
    return st.empty();
}

int main() {
    std::string expr = "{[()]}";
    if (isValid(expr)) {
        std::cout << "The expression is valid." << std::endl;
    } else {
        std::cout << "The expression is invalid." << std::endl;
    }
    return 0;
}
```

## 动态数组

### **1. `vector` 的基本特点**

+ **自动扩展**：不像普通数组，`vector` 允许动态增加元素，容量会自动调整。
+ **连续存储**：底层实现是 **连续的内存块**，类似 `array[]`，支持高效的随机访问 `O(1)`。
+ **提供 STL 方法**：支持 `push_back()`、`pop_back()`、`insert()`、`erase()` 等操作。
+ **与指针兼容**：支持 `begin()` 和 `end()` 获取指针，可与 C 语言风格数组互操作。

------

### **2. `vector` 的基本用法**

**（1）声明和初始化**

```cpp
#include <iostream>
#include <vector>

using namespace std;

int main() {
    vector<int> v1;                // 空 vector
    vector<int> v2(10);            // 长度为 10，默认值 0
    vector<int> v3(5, 100);        // 长度 5，所有元素初始化为 100
    vector<int> v4 = {1, 2, 3, 4}; // 使用列表初始化
    vector<int> v5(v4);            // 复制 v4

    return 0;
}
```

------

**（2）基本操作**

**添加和删除元素**

```c++
vector<int> v;

v.push_back(10);   // 追加元素到末尾
v.push_back(20);
v.push_back(30);

v.pop_back();      // 移除最后一个元素（删除 30）
```

**访问元素**

```c++
cout << v[0] << endl;     // 方式1：数组风格（不检查越界）
cout << v.at(0) << endl;  // 方式2：使用 at() 方法（会检查越界）
cout << v.front() << endl; // 访问第一个元素
cout << v.back() << endl;  // 访问最后一个元素
```

------

**（3）遍历 `vector`**

**普通 `for` 循环**

```c++
for (size_t i = 0; i < v.size(); i++) {
    cout << v[i] << " ";
}
```

**使用 `for-each`**

```c++
for (int x : v) {
    cout << x << " ";
}
```

**使用迭代器**

```c++
for (auto it = v.begin(); it != v.end(); ++it) {
    cout << *it << " ";
}
```

------

### **3. `vector` 的高级操作**

**（1）插入与删除**

```c++
vector<int> v = {1, 2, 3, 4, 5};

v.insert(v.begin() + 2, 99);   // 在索引 2 位置插入 99
v.erase(v.begin() + 1);        // 删除索引 1 位置的元素
```

------

**（2）修改大小**

```c++
v.resize(10, 42);  // 重新调整大小，填充 42
v.clear();         // 清空所有元素
```

------

**（3）检查 `vector` 的状态**

```c++
cout << v.size();     // 当前元素个数
cout << v.capacity(); // 当前分配的容量
cout << v.empty();    // 是否为空
```

------

### **4. `vector` 的底层原理**

+ `vector` **底层是连续的数组**，会在容量不足时 **扩展**（通常是 2 倍扩容）。
+ `push_back()` **可能会触发重新分配内存**，导致之前的指针或引用失效。

------

### **5. `vector` 在围棋中的应用**

在你的围棋游戏中，可以用 `vector` 存储 **棋子位置**：

```c++
vector<pair<int, int>> blackPieces; // 存黑子坐标
vector<pair<int, int>> whitePieces; // 存白子坐标
```

你可以用 `push_back()` 添加棋子，用 `erase()` 删除被吃的棋子。

如果想存储整个棋盘，也可以用 `vector<vector<int>>`：

```c++
vector<vector<int>> board(19, vector<int>(19, 0)); // 19x19 棋盘
```

------

### **6. `vector` vs. 数组 vs. `list`**

| 数据结构           | 访问速度 | 插入/删除            | 是否连续存储 | 适用场景           |
| ------------------ | -------- | -------------------- | ------------ | ------------------ |
| `vector`           | **O(1)** | 末尾 O(1)，中间 O(n) | ✅            | 需要动态扩展数组时 |
| 数组（`array[]`）  | **O(1)** | ❌ (大小固定)         | ✅            | 固定大小，访问快   |
| `list`（双向链表） | O(n)     | **O(1)（任意位置）** | ❌            | 频繁插入/删除      |

------

### **7. 总结**

✅ `vector` 是 C++ 中 **最常用的动态数组**，适用于 **大部分** 需要存储数据的场景，特别是：

+ **需要动态扩展** 时（如棋盘状态、路径存储）。
+ **需要随机访问** 时（`vector[i]` 访问快）。
+ **插入删除不频繁**（中间插入删除较慢）。
