---
tags: [java]
date: 2026-08-13
source: ""
status: 摄取
---

# Java常用类库

[TOC]

## lang包

### Math类

> 来自 `java.lang.Math`，无需导入

#### 常用方法

| 方法 | 描述 |
|------|------|
| `Math.max(x, y)` | 返回两个数的最大值 |
| `Math.min(x, y)` | 返回两个数的最小值 |
| `Math.sqrt(x)` | 返回 x 的平方根 |
| `Math.abs(x)` | 返回 x 的绝对值 |
| `Math.pow(a, b)` | 返回 a 的 b 次方 |
| `Math.round(x)` | 四舍五入取整 |
| `Math.ceil(x)` | 向上取整 |
| `Math.floor(x)` | 向下取整 |
| `Math.random()` | 返回 [0.0, 1.0) 之间的随机数 |

#### Math.random()

返回一个介于 0.0（含）和 1.0（不含）之间的随机数。

```java
int randomNum = (int)(Math.random() * 101);  // 0 to 100
```

## io包

> 自底向上

### 字节输入流

#### InputStream

是字节流的抽象基类，提供了最基本的读取方法

```java
int read()                          // 读取单个字节（0~255），返回-1表示EOF
int read(byte[] b)                  // 读取多个字节
int read(byte[] b, int off, int len) // 读取指定范围
void close()                        // 关闭流
```

实现类

| 类名 | 数据来源 | 用途 |
|------|----------|------|
| **FileInputStream** | 文件 | 从文件读取字节 |
| **ByteArrayInputStream** | 内存字节数组 | 模拟数据源、缓存数据 |
| **PipedInputStream** | 管道 | 线程间传输数据 |
| **Socket.getInputStream()** | 网络连接 | 网络通信 |

示例

```java
class ReadBytes {
    public static void main(String[] args) throws IOException {
        FileInputStream fis = new FileInputStream("imememy/test.txt");
        int first = 0;
        try {
            while (first != -1) {
                first = fis.read();
                System.out.println(first);
            }
        } catch (IOException e) {
            System.err.println("wrong");
        }
        fis.close();
    }
}
```

#### BufferedInputStream

字节流的加强版本，增加缓冲区，减少底层访问次数，提高性能。通常包装在其他输入流外部（例如 `FileInputStream`）。

构造函数

```java
BufferedInputStream(InputStream in)           // 默认缓冲区 8192 字节
BufferedInputStream(InputStream in, int size) // 自定义缓冲区大小
```

#### DataInputStream

可以解析字节，能够读取 Java 基本类型：

| 方法 | 描述 |
|------|------|
| `readByte()` | 读取一个字节（8位） |
| `readInt()` | 读取四个字节的整数（32位） |
| `readLong()` | 读取八个字节的长整数（64位） |
| `readDouble()` | 读取八个字节的双精度浮点数 |
| `readBoolean()` | 读取一个字节的布尔值 |

示例

```java
public class TestDataOutputStream {
    public static void main(String[] args) throws Exception {
        DataOutputStream dos = new DataOutputStream(new FileOutputStream("imememy/test.txt"));
        dos.writeBoolean(true);  // 存储为0001
        dos.writeBoolean(false); // 存储为0000
        dos.close();
    }
}
```

**注意**：DataInputStream 还有个读取字符串的 `readUTF()` 方法，但该方法只能读取由 `DataOutputStream.writeUTF()` 写入的字符串，因为前两个字节是字符串长度。

### 字节输出流

#### OutputStream

字节输出流的抽象基类

```java
void write(int b)                       // 写入单个字节
void write(byte[] b)                    // 写入字节数组
void write(byte[] b, int off, int len)  // 写入指定范围
void flush()                            // 刷新缓冲区
void close()                            // 关闭流
```

实现类

| 类名 | 数据去向 | 用途 |
|------|----------|------|
| **FileOutputStream** | 文件 | 向文件写入字节 |
| **ByteArrayOutputStream** | 内存字节数组 | 缓存数据 |

#### BufferedOutputStream

带缓冲的字节输出流，减少底层写入次数

```java
BufferedOutputStream(OutputStream out)           // 默认缓冲区
BufferedOutputStream(OutputStream out, int size) // 自定义缓冲区
```

#### DataOutputStream

写入 Java 基本类型到字节流

```java
writeByte(int v)     // 写入字节
writeInt(int v)      // 写入 int
writeLong(long v)    // 写入 long
writeDouble(double v)// 写入 double
writeBoolean(boolean v) // 写入布尔
writeUTF(String s)   // 写入 UTF-8 字符串（含长度前缀）
```

### 字符输入流

#### Reader

是处理字符流的抽象基类

```java
int read()                    // 读取单个字符（0~65535），返回-1表示EOF
int read(char[] cbuf)         // 将字符读入数组，返回读取的字符数
```

#### InputStreamReader

桥接类，将字节流转换为字符流，可以指定字符集

```java
new InputStreamReader(new FileInputStream("test.txt"), "UTF-8")
```

#### BufferedReader

继承自 Reader，带缓冲的字符输入流，默认缓冲区 8192 个字符（8KB）

```java
BufferedReader(Reader in)           // 默认缓冲区大小
BufferedReader(Reader in, int size) // 自定义缓冲区大小
```

参数 `Reader in` 可以是 `FileReader`、`InputStreamReader`、`StringReader` 等。

### 字符输出流

#### Writer

字符输出流的抽象基类

```java
void write(int c)                       // 写入单个字符
void write(char[] cbuf)                 // 写入字符数组
void write(String str)                  // 写入字符串
void write(String str, int off, int len)// 写入字符串指定范围
void flush()                            // 刷新缓冲区
void close()                            // 关闭流
```

#### OutputStreamWriter

桥接类，将字符流转换为字节流

```java
new OutputStreamWriter(new FileOutputStream("test.txt"), "UTF-8")
```

#### BufferedWriter

带缓冲的字符输出流

```java
BufferedWriter(Writer out)           // 默认缓冲区
BufferedWriter(Writer out, int size) // 自定义缓冲区
```

### IO类关系速查

| 类型 | 字节流（抽象基类） | 字符流（抽象基类） |
|------|-------------------|-------------------|
| 输入 | InputStream | Reader |
| 输出 | OutputStream | Writer |
| 文件 | FileInputStream / FileOutputStream | FileReader / FileWriter |
| 缓冲 | BufferedInputStream / BufferedOutputStream | BufferedReader / BufferedWriter |
| 基本类型 | DataInputStream / DataOutputStream | — |
| 桥接 | — | InputStreamReader / OutputStreamWriter |

### File类

> 来自 `java.io.File`

| 方法 | 返回类型 | 描述 |
|------|----------|------|
| `canRead()` | boolean | 测试文件是否可读 |
| `canWrite()` | boolean | 测试文件是否可写 |
| `createNewFile()` | boolean | 创建一个空文件 |
| `delete()` | boolean | 删除文件 |
| `exists()` | boolean | 测试文件是否存在 |
| `getName()` | String | 返回文件的名称 |
| `getAbsolutePath()` | String | 返回文件的绝对路径 |
| `getParent()` | String | 返回父目录路径 |
| `length()` | long | 返回文件的大小（字节） |
| `list()` | String[] | 返回目录中的文件数组 |
| `listFiles()` | File[] | 获取目录的全部文件 |
| `mkdir()` | boolean | 创建一个目录 |
| `mkdirs()` | boolean | 创建多级目录 |
| `isDirectory()` | boolean | 是否为目录 |
| `isFile()` | boolean | 是否为文件 |
| `renameTo(File dest)` | boolean | 重命名/移动文件 |
| `lastModified()` | long | 返回最后修改时间戳 |

## time包

### LocalDateTime

记录时间和日期，它是不可变对象，线程安全，可以用

```java
LocalDateTime now = LocalDateTime.now();
```

用当前时间创建一个对象，此外，它还可以解析字符串来创建对象

获取各字段方法：

```java
now.getYear();         // 年份，如 2025
now.getMonthValue();   // 月份（1-12）
now.getDayOfMonth();   // 日（1-31）
now.getDayOfWeek();    // 星期几（枚举，如 MONDAY）
now.getHour();         // 小时（0-23）
now.getMinute();       // 分钟（0-59）
now.getSecond();       // 秒（0-59）
now.getNano();         // 纳秒
```

## math包

### BigInteger

> 需要导入 `java.math.BigInteger`

#### 构造

1. 静态 `valueOf()` 方法（效率比字符串构造高）

   ```java
   BigInteger a = BigInteger.valueOf(100); // 参数为 long
   ```

2. 通过字符串构造

   ```java
   BigInteger b = new BigInteger("12345678901234567890"); // 支持负数
   ```

3. 通过字符串和进制数构造

   ```java
   BigInteger c = new BigInteger("FF", 16); // 打印c显示为255
   ```

#### 使用

BigInteger 是不可变对象，`add()` 等方法不会修改自身而是返回新对象

```java
bigInt.add(BigInteger.valueOf(5)); // 错误，不改变自身
bigInt = bigInt.add(other);        // 正确写法
```

常用方法：`add()`、`multiply()`、`divide()`

## net包

### HttpURLConnection

> 来自 `java.net.HttpURLConnection`

#### 构造

1. 建立 URL 对象：`URL url = new URL("https://grok.com/")`
2. 使用 URL 类的 `openConnection()` 方法打开链接

   ```java
   HttpURLConnection conn = (HttpURLConnection) url.openConnection();
   ```

#### 初始化及使用

1. 使用 `setRequestMethod(String method)` 设置 HTTP 请求方法（GET, POST, PUT, DELETE 等）

   ```java
   conn.setRequestMethod("POST"); // 默认GET
   ```

2. 添加请求头字段

   ```java
   conn.setRequestProperty("User-Agent", "Mozilla/5.0 ...");
   ```

3. 获取相应的输入流

   ```java
   InputStream input = conn.getInputStream();
   ```

#### 关闭

```java
conn.disconnect();
```

## util包

### HashMap

#### merge(key, value, remappingFunction)

如果 key 不存在，就放进去；如果 key 已存在，就用函数把"旧值 + 新值"合并成一个新值。

| 参数 | 含义 |
|------|------|
| key | 键 |
| value | key 不存在时用的值 |
| remappingFunction | key 已存在时怎么合并 |

`remappingFunction` 接收两个参数，一个是方法里的 value，一个是 HashMap 里的 value

```java
cnt.merge(a[i], 1, Integer::sum); // 如果没有这个键值对，则初始化为1
```

### Deque

> 来自 `java.util.Deque`

**Double-Ended Queue（双端队列）**，可以在两端添加和删除元素。

#### 常见实现类

| 类名 | 特点 |
|------|------|
| `ArrayDeque` | 基于数组，常用，效率高，不允许存 `null` |
| `LinkedList` | 基于链表，也可用于栈/队列 |

#### 实现栈

| 方法名 | 作用 | 等价方法 |
|--------|------|----------|
| `push(E e)` | 压栈（插入到顶部） | `addFirst(e)` |
| `pop()` | 弹栈（移除顶部元素） | `removeFirst()` |
| `peek()` | 查看栈顶元素但不移除 | `peekFirst()` |
| `isEmpty()` | 判断栈是否为空 | — |
| `size()` | 返回栈中元素个数 | — |

### Map

> 来自 `java.util.Map`

#### 常见实现类

| 类名 | 特点 |
|------|------|
| **`HashMap`** | 最常用，**无序**，允许 `null` 键和多个 `null` 值 |
| `LinkedHashMap` | 有**插入顺序**，比 HashMap 略慢 |
| `TreeMap` | 有**键的自然顺序**（或自定义比较器） |
| `Hashtable` | 古老线程安全版（已过时，不推荐） |
| `ConcurrentHashMap` | 并发安全，适用于多线程 |

#### 常用方法

| 方法名 | 作用 |
|--------|------|
| `put(K, V)` | 添加键值对，若键已存在则覆盖旧值 |
| **`get(K)`** | 获取键对应的值 |
| `remove(K)` | 删除指定键的映射 |
| `containsKey(K)` | 是否包含指定键 |
| `containsValue(V)` | 是否包含指定值 |
| `isEmpty()` | 判断是否为空 |
| `size()` | 键值对数量 |
| `keySet()` | 返回所有键的集合 |
| `values()` | 返回所有值的集合 |
| `entrySet()` | 返回键值对的集合（可用于遍历） |

#### 初始化

可以用双括号初始化

```java
Map<Character, Character> pairs = new HashMap<Character, Character>() {{
    put(')', '(');
    put(']', '[');
    put('}', '{');
}}; // 第一层括号是匿名内部类，第二层括号是实例初始化块
```

缺点：会带来**额外的类文件**（内存和序列化不友好）

建议这样写（Java 9+）

```java
Map<Character, Character> pairs = Map.of(
    ')', '(',
    ']', '[',
    '}', '{'
);
```