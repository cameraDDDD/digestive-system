---
tags: [java]
date: 2026-07-29
source: ""
status: 大便
---

# 函数式接口

> 都定义在`java.util.function`包中

## 四大核心接口

### 1. Consumer\<T\> 消费型接口

对一个对象进行操作,不返回值

**方法签名**:`void accept(T t)`

### 2. Supplier\<T\\> 供给型接口

返回类型为T的对象

**方法签名**:`T get()`

### 3. Function<T,R> 函数型接口

对类型为T的对象进行操作,返回R类型的对象

**方法签名**:`R apply(T t)`

### 4. Predicate\<T\>  断言型接口

确定类型为T的对象是否满足某约束,返回布尔值

**方法签名**:`boolean test(T t)`

**用途**:作为`ArrayList`类的`removeIf()`方法的参数,移除符合条件的元素



## 其它函数式接口

### `BiFunction`<T, U, R>

二元函数

**方法签名**：`R apply(T t, U u)`

### `UnaryOperator`\<T\>

`Function`的子接口

**方法签名**：`T apply(T t)`

### `BinaryOperator`\<T\>

`BiFunction`的子接口

**方法签名**: `T apply(T ti,T t2)`

如:`Integer::s

### `Comparator`\<T\>

比较器

**方法签名:**`int compare(T t1, T t2)`

Comparator接口还包含很多的静态方法来创建比较器

## `Runnable`

线程

**方法签名:**`void run();`
