---
tags: [java]
date: 2026-07-29
source: ""
status: 大便
---

# Java的IO类介绍

> 自底向上

## 输入流

### InputStream

是字节流的抽象基类,提供了最基本的读取方法

```java
int read() // 读取单个字节（0~255），返回-1表示EOF
int read(byte[] b) // 读取多个字节
int read(byte[] b, int off, int len) // 读取指定范围
void close() // 关闭流
```

实现类

| 类名                        | 数据来源     | 用途                 |
| --------------------------- | ------------ | -------------------- |
| **FileInputStream**         | 文件         | 从文件读取字节       |
| **ByteArrayInputStream**    | 内存字节数组 | 模拟数据源、缓存数据 |
| **PipedInputStream**        | 管道         | 线程间传输数据       |
| **Socket.getInputStream()** | 网络连接     | 网络通信             |

示例

```java
class ReadBytes {
    public static void main(String[] args) 
        throws IOException {
        FileInputStream fis = new FileInputStream("imememy/test.txt");
        //中文采用UTF-8编码,每个汉字一般情况下占3个字节
        //BufferedInputStream bis=new BufferedInputStream(fis);//增加缓冲
        int first=0;
        try {
            while (first!=-1) {
                first=fis.read();
                System.out.println(first);
            }       
        } catch (IOException e) {
            System.err.println("wrong");
        }
        fis.close();
    }
}
```



### BufferedInputStream

是字节流的加强版本,增加缓冲区,减少底层访问次数,提高性能

通常包装在其他输入流外部（例如 `FileInputStream`），以增加缓冲功能而不改变原始流的功能

#### 构造函数

1. `BufferedInputStream(InputStream in)`：创建一个带有默认大小缓冲区（通常是8192字节）的 `BufferedInputStream`。
2. `BufferedInputStream(InputStream in, int size)`：创建一个具有指定字节大小缓冲区的 `BufferedInputStream`



### DataInputStream

可以解析字节,能够读取Java基本类型:

+ readByte()：读取一个字节（8位）

+ readInt()：读取四个字节的整数（32位）

+ readLong()：读取八个字节的长整数（64位）

+ readDouble()：读取八个字节的双精度浮点数

+ readBoolean()：读取一个字节的布尔值

示例

```java
public class TestDataOutputStream {
    public static void main(String[] args) throws Exception{
        DataOutputStream dos=new DataOutputStream(new FileOutputStream("imememy/test.txt"));
        dos.writeBoolean(true);//存储为0001
        dos.writeBoolean(false);//存储为0000
        dos.close();
    }
}
```

**注意**:DataInputStream还有个读取字符串的readUTF()方法,但该方法只能读取由DataOutputStream使用writeUTF()方法写入的字符串,因为该字符串的前两个字节的内容是字符串长度

### Reader

是处理字符流的抽象基类,定义了一些重要方法

+ `int read() throws IOException`：读取单个字符。返回读取的字符表示为一个整数（0 到 65535），如果已到达流末尾，则返回 -1。
+ `int read(char[] cbuf) throws IOException`：将字符读入数组。**返回读取的字符数**，如果已经到达流末尾，则返回 -1。

### InputStreamReader

是一个桥接类,将字节流转换为字符流,可以指定字符集

```java
new InputStreamReader(new FileInputStream("test.txt"), "UTF-8")
```



### BufferedReader

继承自Reader类,是带缓冲的字符输入流,默认内部字符数组大小(缓冲区)是8192个字符(8KB)

#### 构造方法

```java
BufferedReader(Reader in)                 // 使用默认缓冲区大小
BufferedReader(Reader in, int size)       // 自定义缓冲区大小

```

由此可见,BufferedReader只能作为Reader的包装

**参数 `Reader in`**:

+ 可以是 `FileReader`（读文件）
+ 也可以是 `InputStreamReader`（字节流转字符流）
+ 甚至是 `StringReader`（字符串作为数据源）
