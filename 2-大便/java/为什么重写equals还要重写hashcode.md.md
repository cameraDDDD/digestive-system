---
tags: [java]
date: 2026-07-29
source: ""
status: 大便
---

# 为什么重写equals还要重写hashcode

在 Java 中，如果你**重写了 `equals` 方法**，通常也**必须重写 `hashCode` 方法**，原因是：

> **`hashCode` 和 `equals` 之间有一个“必须保持一致”的契约（规范）！**

这个契约的核心是：

1. 如果两个对象通过 `equals` 比较是相等的（即 `a.equals(b)` 返回 `true`），
2. 那么它们的 `hashCode` 也**必须相同**（即 `a.hashCode() == b.hashCode()`）。

------

如果你只重写了 `equals` 而不重写 `hashCode`，会出什么问题呢？
 👉 **哈希类容器（比如 `HashMap`、`HashSet`、`Hashtable`）会出错！**

简单举个例子：

```
java复制编辑Set<Person> set = new HashSet<>();
set.add(new Person("Alice", 20));
System.out.println(set.contains(new Person("Alice", 20)));
```

+ 如果你只重写了 `equals`，**但 `hashCode` 没改**，即使 `equals` 说它们是同一个人，
+ `HashSet` 查找的时候是先根据 `hashCode` 快速定位的，
+ 结果因为 `hashCode` 不一致，**它找不到对象，返回 `false`！**

------

🔵 为什么要这么设计？

+ 因为哈希容器（HashSet、HashMap）是**先用 `hashCode` 快速找到对象所在的桶**，然后**再用 `equals` 精确比对**。
+ 如果 `hashCode` 不一致，就直接认为**肯定不同**，连 `equals` 都不会调用。

------

总结一句话：

> **重写了 `equals`，一定要保证 `hashCode` 也一致地重写！否则在集合中表现会很奇怪甚至出bug。**