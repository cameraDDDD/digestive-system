---
tags: [java]
date: 2026-07-29
source: ""
status: 大便
---




# java工具类

[TOC]











## BigInterger

需要导入`java.math.BigInterger`

### 构造

1. 静态的`valueOf()`方法(效率比字符串构建高)

   ```java
   BigInterger a = BigInterger.valueOf(100);//参数为long
   ```

2. 通过字符串构造

   ```java
   BigInteger b = new BigInteger("12345678901234567890");//支持负数
   ```

3. 通过字符串和进制数构造

   ```java
   BigInteger c = new BigInteger("FF", 16); //打印c显示为255
   ```

### 使用

需要注意的是，BigInteger是不可变对象，add()方法不会修改自身而是返回一个新的对象

```java
bigInt.add(BigInteger.valueOf(5));// 错误，不改变自身
bigInt=bigInt.add(other)// 正确写法
```

1. 相加使用add()方法

2. 相乘用multiply()方法

3. 相除使用divide()方法

   



## HttpURLConnection

### 构造

1. 建立一个url对象`URL url=new URL("https://grok.com/")`

2. 使用**URL类的openConnection()**方法打开链接
   ```java
   HttpURLConnection conn = (HttpURLConnection) url.openConnection()

### 初始化及使用

1. 使用`setRequestMethod(String method)`设置 HTTP 请求的方法(GET, POST, PUT, DELETE 等),如

   ```java
   conn.setRequestMethod("POST");//默认GET
   ```

2. 添加请求头的字段,如

   ```java
   httpURLConnection.setRequestProperty("User-Agent", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36");
   //模拟浏览器发送请求
   ```

3. 获取相应的输入流

   ```java
   InputStream input=conn.getInputStream()
   ```

### 关闭

   ```java
   conn.disconnect()
   ```

## HashMap

### 方法

#### merge(key, value, remappingFunction)

 如果 key 不存在，就放进去；
 如果 key 已存在，就用函数把“旧值 + 新值”合并成一个新值。

| 参数              | 含义                 |
| ----------------- | -------------------- |
| key               | 键                   |
| value             | key 不存在时用的值   |
| remappingFunction | key 已存在时怎么合并 |

remappingFunction接收两个参数,一个是方法里的value,一个是hashmap里的value

**示例**

```java
cnt.merge(a[i], 1, Integer::sum);// 如果没有这个键值对,则初始化为1,fou'z
```





***下面为抽象类***

---



## Deque

> 来自java.util.Deque

`Deque` 是 **Double-Ended Queue（双端队列）** 的缩写,它是 `java.util` 包下的一个接口

**特点**:可以在两端添加和删除元素

### 常见实现类

| 类名         | 特点                                    |
| ------------ | --------------------------------------- |
| `ArrayDeque` | 基于数组，常用，效率高，不允许存 `null` |
| `LinkedList` | 基于链表，，也可用于栈/队列             |

Deque有许多方法用于模拟栈和队列

### 实现栈

| 方法名      | 作用                 | 等价方法        |
| ----------- | -------------------- | --------------- |
| `push(E e)` | 压栈（插入到顶部）   | `addFirst(e)`   |
| `pop()`     | 弹栈（移除顶部元素） | `removeFirst()` |
| `peek()`    | 查看栈顶元素但不移除 | `peekFirst()`   |
| `isEmpty()` | 判断栈是否为空       | -               |
| `size()`    | 返回栈中元素个数     | -               |



## Map

> 来自java.util.Map

### 常见实现类

| 类名                | 特点                                             |
| ------------------- | ------------------------------------------------ |
| **`HashMap`**       | 最常用，**无序**，允许 `null` 键和多个 `null` 值 |
| `LinkedHashMap`     | 有**插入顺序**，比 HashMap 略慢                  |
| `TreeMap`           | 有**键的自然顺序**（或自定义比较器）             |
| `Hashtable`         | 古老线程安全版（已过时，不推荐）                 |
| `ConcurrentHashMap` | 并发安全，适用于多线程                           |

### 常用方法

| 方法名             | 作用                             |
| ------------------ | -------------------------------- |
| `put(K, V)`        | 添加键值对，若键已存在则覆盖旧值 |
| **`get(K)`**       | 获取键对应的值                   |
| `remove(K)`        | 删除指定键的映射                 |
| `containsKey(K)`   | 是否包含指定键                   |
| `containsValue(V)` | 是否包含指定值                   |
| `isEmpty()`        | 判断是否为空                     |
| `size()`           | 键值对数量                       |
| `keySet()`         | 返回所有键的集合                 |
| `values()`         | 返回所有值的集合                 |
| `entrySet()`       | 返回键值对的集合（可用于遍历）   |

### 初始化

可以用双括号初始化

```java
Map<Character, Character> pairs = new HashMap<Character, Character>() {{
    put(')', '(');
    put(']', '[');
    put('}', '{');
}};//第一层括号是匿名内部类,第二层括号是实例初始化块
```

缺点:会带来**额外的类文件**（内存和序列化不友好）

所以建议这样写(java9+)

```java
Map<Character, Character> pairs = Map.of(
    ')', '(', 
    ']', '[', 
    '}', '{'
);
```



