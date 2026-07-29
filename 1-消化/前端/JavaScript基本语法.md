---
tags: [前端]
date: 2026-07-29
source: ""
status: 消化
---

# JavaScript基本语法





## 声明

JavaScript有三种声明方式

**var**

> 声明一个变量,可选择将其初始化一个值

**let**

> 声明一个块级作用域的局部变量,可选择将其初始化为一个值

**const**

> 声明一个块级作用域的只读命名常量

JavaScript 过去允许给未声明的变量赋值,这会创建一个未声明的全局变量.这在严格模式下是一个错误,有关彻底避免使用它

<u>let</u>和<u>const</u>声明会限制在声明所在的块语句中

```shell
if (Math.random() > 0.5) {
  const y = 5;
}
console.log(y); // ReferenceError: y is not defined
```

