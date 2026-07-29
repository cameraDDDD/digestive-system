---
tags: [java]
date: 2026-07-29
source: ""
status: 大便
---

# java方法重载

####  概念

方法重载是指在**同一个类**中，定义**多个方法**，这些方法的**方法名相同**，但**参数列表不同**（参数的类型、数量或顺序不同），Java 通过这些不同的参数列表来区分方法。

**例**

```java
static int plusMethodInt(int x, int y) {
  return x + y;
}

static double plusMethodDouble(double x, double y) {
  return x + y;
}

public static void main(String[] args) {
  int myNum1 = plusMethodInt(8, 5);
  double myNum2 = plusMethodDouble(4.3, 6.26);
  System.out.println("int: " + myNum1);
  System.out.println("double: " + myNum2);
}
```

**chatGPT例**

```java
public class OverloadingExample {
    // 方法1：无参数
    public void show() {
        System.out.println("无参数的 show 方法");
    }

    // 方法2：一个 int 参数
    public void show(int a) {
        System.out.println("带一个 int 参数的 show 方法: " + a);
    }

    // 方法3：两个 int 参数
    public void show(int a, int b) {
        System.out.println("带两个 int 参数的 show 方法: " + a + ", " + b);
    }

    // 方法4：一个 double 参数
    public void show(double a) {
        System.out.println("带一个 double 参数的 show 方法: " + a);
    }

    // 方法5：参数类型顺序不同
    public void show(String s, int a) {
        System.out.println("参数顺序不同的 show 方法: " + s + ", " + a);
    }

    public static void main(String[] args) {
        OverloadingExample obj = new OverloadingExample();
        obj.show();
        obj.show(10);
        obj.show(10, 20);
        obj.show(3.14);
        obj.show("Hello", 5);
    }
}

```

### 方法重载的特点

+ **方法名相同**，但**参数列表不同**。
+ **返回值类型可以相同或不同**，但不能仅靠返回值类型来区分方法。
+ **访问修饰符（public、private、protected 等）可以不同**，但通常保持一致。
+ **可以抛出不同的异常**，但异常不会影响方法重载的判定。

### 方法重载的好处

+ **提高代码的可读性和可维护性**：相似功能的方法可以使用相同的方法名，减少记忆成本。
+ **增强程序的灵活性**：可以适应不同类型或数量的参数，而无需定义多个不同的方法名。

## 注意
仅改变返回值类型不会构成方法重载，例如：

```java
public int add(int a, int b) { return a + b; }
public double add(int a, int b) { return a + b; } // ❌ 编译错误，方法名和参数相同，仅返回值不同
```
上面的代码会报错，因为 Java 仅通过**方法签名（方法名 + 参数列表）**来判断重载，而不会考虑返回值。