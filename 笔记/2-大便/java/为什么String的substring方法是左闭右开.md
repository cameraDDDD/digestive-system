---
tags: [java]
date: 2026-07-29
source: ""
status: 大便
---

# 为什么String的substring方法是左闭右开

Java 的 `substring(beginIndex, endIndex)` 之所以是**左闭右开** `[beginIndex, endIndex)`，主要是出于 **一致性**、**简化实现** 和 **减少出错** 三个方面的考虑。

------

## 1️⃣ 一致性（与数组/集合的习惯保持一致）

+ 在 Java 里，很多 API 的区间表示都是 **左闭右开**：

  + `List.subList(fromIndex, toIndex)`
  + `Arrays.copyOfRange(from, to)`
  + `for (int i = start; i < end; i++)`

+ 好处是：**`end - start` 就是子串的长度**，不需要再加减 1。

+ 例子：

  ```java
  String s = "abcdef";
  String sub = s.substring(2, 5); // [2, 5) -> cde
  System.out.println(sub.length()); // 5-2 = 3
  ```

------

## 2️⃣ 实现更简单

`substring` 本质是用字符数组 `char[]` 切片。

+ 如果是左闭右开，就可以直接用 `for (int i = begin; i < end; i++)` 复制字符。
+ 如果是左闭右闭（`[begin, end]`），就得写成 `i <= end`，还得注意数组越界风险。
+ 左闭右开也方便在切割字符串时直接用前一个的 `end` 作为下一个的 `begin`，不会出现重叠或遗漏。

------

## 3️⃣ 避免 off-by-one 错误

初学者最容易写错的就是 **多取一个或少取一个**。

+ 例如分段处理 `"abcdef"`：

  ```java
  s.substring(0, 3) // abc
  s.substring(3, 6) // def
  ```

  两段刚好拼回去，没有重叠也没有丢字符。

+ 如果是左闭右闭，就要手动 `end+1`，容易错。

------

## 📌 总结

Java 的 `substring` 选择 **左闭右开** `[beginIndex, endIndex)`：

+ 与 Java 其他 API（`for` 循环、数组切片等）保持一致
+ 子串长度直接等于 `endIndex - beginIndex`
+ 切片实现更自然，减少 off-by-one 错误