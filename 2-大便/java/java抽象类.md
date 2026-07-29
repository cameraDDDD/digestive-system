---
tags: [java]
date: 2026-07-29
source: ""
status: 大便
---

# java抽象类

### 语法

```java
abstract class 类名 {
    // 成员变量
    // 构造方法
    // 抽象方法
    // 具体方法
}
```

### 简单示例

```java
// 定义一个抽象类 Animal
abstract class Animal {
    // 成员变量
    protected String name;

    // 构造方法
    public Animal(String name) {
        this.name = name;
    }

    // 抽象方法（子类必须实现）
    public abstract void makeSound();

    // 具体方法（子类可以直接使用）
    public void sleep() {
        System.out.println(name + " is sleeping.");
    }
}

// 子类 Dog 继承抽象类 Animal
class Dog extends Animal {
    public Dog(String name) {
        super(name); // 调用父类的构造方法
    }

    // 实现抽象方法
    @Override
    public void makeSound() {
        System.out.println(name + " says: Woof!");
    }
}

// 测试类
public class Main {
    public static void main(String[] args) {
        // Animal animal = new Animal("Generic"); // 错误：不能实例化抽象类
        Dog dog = new Dog("Buddy");
        dog.makeSound(); // 输出: Buddy says: Woof!
        dog.sleep();     // 输出: Buddy is sleeping.
    }
}
```

