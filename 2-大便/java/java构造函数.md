---
tags: [java]
date: 2026-07-29
source: ""
status: 大便
---

# java构造函数

Java 中的构造函数是一种用于初始化对象**的特殊方法**。 创建类的对象时调用构造函数。它可用于设置对象属性的初始值。

当我们使用`Main myObj = new Main();`时，前一个`Main`表示`myobj`对象所属的类，后一个`Main`就是构造函数，它由new关键字调用。

默认情况下，所有类都有构造函数：如果您不创建类构造函数 Java 会创建一个。

**自行创建构造函数可用来设定初值**：

```java
// Create a Main class
public class Main {
  int x;  // Create a class attribute
  // Create a class constructor for the Main class
  public Main(int a) {
    x = a;  
  }
  public static void main(String[] args) {
    Main myObj = new Main(10);// Set the initial value for the class attribute x
    System.out.println(myObj.x); // Print 10
  }
}
```

构造函数没有返回值

