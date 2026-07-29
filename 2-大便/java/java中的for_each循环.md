---
tags: [java]
date: 2026-07-29
source: ""
status: 大便
---

# java中的for_each循环

## 语法

```java
for (type variableName : arrayName) {
  // code block to be executed
}
```

":"其实就相当于python里的"in"

## 例

```java
String[] cars = {"Volvo", "BMW", "Ford", "Mazda"};
for (String i : cars) {
  System.out.println(i);
}
```

### 二维数组的for-each循环

```java
int[][] myNumbers = { {1, 2, 3, 4}, {5, 6, 7} };
for (int[] row : myNumbers) {
  for (int i : row) {
    System.out.println(i);
  }
}
```

而**foreach()**方法又是另一个概念