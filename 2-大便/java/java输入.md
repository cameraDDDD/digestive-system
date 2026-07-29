---
tags: [java]
date: 2026-07-29
source: ""
status: 大便
---

# java输入

在java中,我们用对象来处理输入,输入对象由位于 `java.util` 包中的`Scanner` 类创建,它可以从不同的数据源(如键盘输入、文件、字符串等)中读取和解析基本数据类型和字符串



## 基本使用

首先,导入`java.util`包的`Scanner`类

```java
import java.util.Scanner;
```

将输入打印到屏幕

```java
import java.util.Scanner;
public class ScannerExample {
    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in)) {
            System.out.println(input.nextLine());
        }
    }
}
```



## 构造方法

`Scanner`类提供了多种构造函数,可以用不同的参数从不同的数据源中读取数据

### 从标准输入读取

```java
Scanner inputObj = new Scanner(System.in);
```

### 从文件读取

```java
Scanner fileScanner = new Scanner(file);//file是File对象
```

### 从字符串读取

```java
String input = "Hello 123";
Scanner stringScanner = new Scanner(input);
```

### 从路径读取

```java
Scanner pathScanner = new Scanner(Paths.get("data.txt"));
```

要注意,数据的输入并不从创建对象开始,而是从调用如(`nextline()`)这样的方法时开始

`Obj.nextline()`类似于`Obj=input()`



## 输入方法

对于不同数据类型的读取,`Scanner`的实例有不同的方法

| Method          | Description                           |
| :-------------- | :------------------------------------ |
| `nextBoolean()` | Reads a `boolean` value from the user |
| `nextByte()`    | Reads a `byte` value from the user    |
| `nextDouble()`  | Reads a `double` value from the user  |
| `nextFloat()`   | Reads a `float` value from the user   |
| `nextInt()`     | Reads a `int` value from the user     |
| `nextLine()`    | Reads a `String` value from the user  |
| `nextLong()`    | Reads a `long` value from the user    |
| `nextShort()`   | Reads a `short` value from the user   |



使用不同的方法来读取各种类型的数据:

```java
import java.util.Scanner;

class Main {
  public static void main(String[] args) {
    Scanner myObj = new Scanner(System.in);

    System.out.println("Enter name, age and salary:");

    // 字符串输入
    String name = myObj.nextLine();

    // 数字输入
    int age = myObj.nextInt();
    double salary = myObj.nextDouble();

    // 打印输入
    System.out.println("Name: " + name);
    System.out.println("Age: " + age);
    System.out.println("Salary: " + salary);
    myObj.close();
  }
}
```

注意:如果输入的数据类型不匹配,java会抛出异常

**可以使用`hasNextLine()`方法来判断是否读取完**