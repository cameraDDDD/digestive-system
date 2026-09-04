---
tags: [java]
date: 2026-07-29
source: ""
status: 大便
---

# 小知识点

[toc]

## 变量

+ 只有成员变量才有默认值,局部变量没有默认值,访问未初始化的局部变量会报错
+ 引用变量的默认值都是null

## 枚举

+ java中的枚举是表示常量的特殊类
+ 枚举类型具有  `values()` 方法,该方法返回所有枚举常量的数组

## 时间

+ 要显示日期,导入`java.time.LocalDate`类,并对其使用`now()`方法即可

  ```java
  LocalDate myObj = LocalDate.now(); // Create a date object
      System.out.println(myObj); // Display the current date
  ```

+ 要显示时间,把`LocalDate`换成`LocalTime`就行

+ 要同时显示当前日期和时间，请导入  `java.time.LocalDateTime` 类,输出将如下所示： 

  ```java
   2025-02-07T10:58:19.378653 //'T'用于将日期和时间分开
  ```

## 迭代器

+ 增强型 `for` 循环（`for-each`）是为集合类型（如 `List`）而设计的,而不是 `Iterator`.增强型 `for` 循环底层会自动使用 `Iterator`,但是不能直接将 `Iterator` 传给它
+ 迭代器类在使用中访问集合类,用迭代器的`remove`方法可以删除与之关联的集合类中的元素

## for-each 循环

+ 语法：`for (type variable : arrayOrCollection) { ... }`,冒号相当于 Python 里的 `in`

  ```java
  String[] cars = {"Volvo", "BMW", "Ford", "Mazda"};
  for (String s : cars) {
    System.out.println(s);
  }
  ```

+ 二维数组的 for-each 需要嵌套

  ```java
  int[][] myNumbers = { {1, 2, 3, 4}, {5, 6, 7} };
  for (int[] row : myNumbers) {
    for (int i : row) {
      System.out.println(i);
    }
  }
  ```

+ 注意与集合的 `forEach()` 方法区分开,它们是两个不同的概念

## 包装器

+ `int`是原始类型,而`Integer`是包装器类
+ 使用`intValue()`获取与相应的包装器对象关联的值
+ 如果你有一个 `Integer` 对象,Java 会自动将它转换回 `int` 类型,比如做加法时
+ `String`不能通过(`int`)强转为整形,只能通过`Integer.parseInt()`方法转换
+ 拆箱和装箱是编译器执行的,编译器在生成字节码时会插入必要的方法

## File

+ 用`createNewFile()` 创建文件会接触磁盘，可能抛 `IOException`

+ `renameTo()` 和 `delete()` 不会抛异常，失败只返回 `false`

## 输出

+ 当字符串与数字相加时,数字会自动转化为字符串并与相加的若干字符串相拼接

## `java.lang`

+ `java.lang`中的lang是language的缩写

+ 它在每个java程序中都会被自动导入,相当于隐式的`import java.lang.*`

+ 包括String类,基本数据类型的包装器类,Math类,System类

+ java中所有的类都继承自`java.lang.Object`类(默认)

+ `Object`和`Objects`是两个不同的类

## 正则表达式

+ 在 Java 代码中，`\d` 需要写成 `\\d`，因为 Java 的字符串转义规则和正则表达式语法会**产生冲突**
+ 要匹配 `\`，需要四个反斜杠：`"\\\\"`

## 异常

+  `FileNotFoundException` 是 `IOException` 的子类
+  `Exception(Throwable cause)`可以用"原因"构造一个异常对象

## 泛型

+ 泛型表示可以接受多种类型的变量

+ 自引用泛型,如`public class Transaction implements Comparable<Transaction>`,表示Transaction自己要可以和T比较,也就是Transaction

+ 泛型在运行时会被擦除,也就是说不能这样写

  ```java
  public class UnorderedMaxPQ<T> {
      private Key[] pq;
      private int N;
  
      public UnorderedMaxPQ(int capacity){
          pq=new T[capacity];//错误
      }
  }
  ```

  

## 接口

+ 只要实现了`Comparable`接口，就意味着有`compareTo()`方法就能用`java.util.Arrays.sort(Object[])`静态方法对这个类的数组排序

+ 接口中所有的方法自动的属于`public`,因此不必显式地声明

+ 接口中的域将自动地设为`public static final`

+ 如果超类和接口都有签名一致的默认方法,子类继承时遵循超类优先原则

  

## 注解

+ Java 中的注解本质上是一种特殊的接口,它为各种类,方法,字段打上"标签"
+ 注解相当于一种给JVM看的注释

```java
@Target(ElementType.FIELD)
@Retention(RetentionPolicy.RUNTIME)
public @interface MyAnnotation{
    public int value() default 4;
    public String message()；
}
```

+ 注解底层上是接口，所以value()语法上必须写成“方法”，但语义上是“属性”，调用时`@MyAnnotation(message = "用户名不能为空")`就行
+ 注解里面的成员属性只能是：基本类型，字符串，类对象，枚举，1维数组



## Class类

+ 一切皆对象,即使是一个类,它仍然是`java.lang.Class`类的对象

+ 对类名`.class`就能获得它的Class类,这是一种语法糖

  ```java
  Class<Student> c1 = Student.class;
  //相当于
  Class<Student> c2 = (Class<Student>)Class.forName("包名.Student");//返回Class<?>
  //或
  Class<Student> c3=new Student().getClass();
  ```
  

## 命令行

+ java语言里,程序名并不在`args[]`中,所以`args.length`可能为0

## `List`

+ List只是一个接口,规定了增删改查（add、remove、get、set等）

## `ArrayList`

**扩容规则**：

+ `ArrayList`的默认初始容量为10(数组元素)

+ 如果实现`ArrayList`的数组不够大,新的数组会被创建出来去替换旧数组

+ 新数组容量通常为旧数组的 **1.5 倍**

+ 使用 `ensureCapacity(int minCapacity)` 可以一次性地增加 `ArrayList` 的容量,从而避免多次不必要的扩容操作

+ 一旦能够确定数组列表的大小不再发生变化,就可以调用`trimToSize`方法,垃圾回收器将回收多余的存储空间

+ 使用`get`和`set`可以实现访问和改变数组元素的操作

+ 使用`add`方法插入新元素(可以在任意位置)

+ 使用`remove`方法删除元素

+ 如果要经常在中间位置插入或删除元素,就要考虑链表了

+ 转换为数组的常用方法:

  ```java
  X[] a=new X[list.size()];
  list.toArray(a);
  ```
  
+ 可以使用`for each`循环遍历数组列表

## `LinkedList`

大多数情况下,`ArrayList`要比`LinkedList`更加高效,但`LinkedList`提供了一些独有的方法来更有效地进行某些操作

| Method          | Description        | Try it                                                       |
| :-------------- | :----------------- | :----------------------------------------------------------- |
| `addFirst()`    | 在表头添加元素     | [Try it »](https://www.w3schools.com/java/tryjava.asp?filename=demo_linkedlist_addfirst) |
| `addLast()`     | 在表的末尾添加元素 | [Try it »](https://www.w3schools.com/java/tryjava.asp?filename=demo_linkedlist_addlast) |
| `removeFirst()` | 删除第一个元素     | [Try it »](https://www.w3schools.com/java/tryjava.asp?filename=demo_linkedlist_removefirst) |
| `removeLast()`  | 删除最后一个元素   | [Try it »](https://www.w3schools.com/java/tryjava.asp?filename=demo_linkedlist_removelast) |
| `getFirst()`    | 获取第一个元素     | [Try it »](https://www.w3schools.com/java/tryjava.asp?filename=demo_linkedlist_getfirst) |
| `getLast()`     | 获取最后一个元素   | [Try it »](https://www.w3schools.com/java/tryjava.asp?filename=demo_linkedlist_getlast) |

## 匿名内部类

+ 匿名内部类是用于快速实现接口或继承父类，并直接在代码中就地实例化的匿名类

+ 如
  ```java
  
  s.schedule(new Runnable() {
      @Override
      public void run() {
          System.out.println(Thread.currentThread().getName());
      }
  }
  ```

  

## 静态内部嵌套类

+ 嵌套类相当于隐藏在别的类里的外部类
+ 声明在接口中的内部类自动成为嵌套类

## 继承

+ 子类变量不能存储父类引用,父类变量可以存储子类引用
+ 在同一个构造方法中,不能同时出现this()和super()
+ 有参构造方法默认调用父类的无参

## 构造函数

+ 构造函数是初始化对象的特殊方法,由`new`关键字调用,没有返回值
+ 如果不手动编写构造函数,Java 会自动生成一个无参构造函数
+ 自行创建有参构造函数可用于设定属性初值

  ```java
  public class Main {
    int x;
    public Main(int a) {
      x = a;
    }
  }
  ```

## static

+ `static`方法可以不创建实例直接调用,本质上就是绑定在类上的函数
+ `static`和`public`是正交的概念：static 描述是否依赖实例,public 描述访问权限
+ 静态方法中不能直接访问实例方法和实例变量,只能访问静态成员

  ```java
  public class Main {
    static void myStaticMethod() {
      System.out.println("无需创建对象即可调用");
    }
    public void myInstanceMethod() {
      System.out.println("必须通过对象调用");
    }
  }
  ```

## final

+ 如果一个方法声明为`final`,则该方法不允许被重写

+ 如果一个域被声明为`final`,则该域不允许被改变

+ 如果一个类被声明为`final`,则该类不允许被继承,相当于所有方法自动地成为`final`,但不包括域

  

## 三元运算符

+ 在Java中，三元运算符 `condition ? expression1 : expression2` 的结果类型是由 `expression1` 和 `expression2` 的类型决定的。具体来说，如果两个表达式的类型不同，Java会尝试进行类型转换（也称为类型提升）以确定一个公共类型

## lambda

+ 甚至不能把lambda表达式赋给一个Object类型的变量,因为Object不是一个函数式接口
+ lambda表达式的本质:作为函数式接口的实例

## 方法引用

+ 方法引用,本质上就是lambda表达式
+ 使用要求:接口中的抽象方法签名与方法引用的方法签名一致(除了用类引用实例方法)

+ 特殊情况-->  类::任意实例方法
  + 这种情况下,抽象方法的参数要比引用方法的参数多一个,第一个抽象方法的参数作为实例去调用引用的方法

+ 方法引用不能独立存在,总是转化为函数式接口的实例

## 断言

+ 断言的语法是`assert 条件:表达式`表达式唯一的作用是产生一个消息字符串
+ 如果条件为false,则抛出一个`AssertionError`错误
+ 使用`catch (Throwable t) { ... }`捕获Error,虽然不推荐使用,但知道多一点也挺好
+ `assert`就像发烧,在身体出大问题之前引起人们的注意

## 零散知识点汇集

+ 除了for each遍历,还有一个更简单的方法打印数组的所有值,那就是`Arrays.toString(nums)`静态方法,相当于python直接print数组,多维数组可以用功能更强大的`Arrays.deepToString()`

+ 拷贝数组可以用同样来自Arrays的静态方法`Arrays.copyOf(nums,nums.length)`,第二个参数是新数组的长度,因此这个方法通常用来增加数组大小

+ 线程睡眠可以用静态方法`Thread.sleep(1000)`,也可以用`TimeUnit.SECONDS.sleep(1)`,这是一个调用前者的枚举类方法
