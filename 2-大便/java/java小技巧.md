---
tags: [java]
date: 2026-07-29
source: ""
status: 大便
---

# 小技巧



+ 除了for each遍历,还有一个更简单的方法打印数组的所有值,那就是`Arrays.toString(nums)`静态方法,相当于python直接print数组,多维数组可以用功能更强大的`Arrays.deepToString()`

+ 拷贝数组可以用同样来自Arrays的静态方法`Arrays.copyOf(nums,nums.length)`,第二个参数是新数组的长度,因此这个方法通常用来增加数组大小

+ 线程睡眠可以用静态方法`Thread.sleep(1000)`,也可以用`TimeUnit.SECONDS.sleep(1)`,这是一个调用前者的枚举类方法

  