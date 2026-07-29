---
tags: [java]
date: 2026-07-29
source: ""
status: 大便
---

# java字符串


## 一些字符串方法

1. `length()`返回字符串的长度
2. `toUpperCase()`返回大写字符串
3. `toLowerCase()`返回小写字符串
4. `concat()`拼接字符串
5. `indexOf("text")`返回"text"在主串首次出现的索引
6. `charAt(n)`返回下标为n的字符
7. `toCharArray`转化为字符数组

8. `split("\\s")`按空白字符将字符串转化为字符串数组



## 修改字符串

在 Java 中，`String` 对象是不可变的（immutable），这意味着一旦创建，字符串的内容就不能被修改。因此，无法直接改变字符串中某个字符。不过，你可以通过以下几种方法实现“修改”字符串的效果：

------

### 方法一：使用 `char` 数组

1. 将字符串转换为字符数组。
2. 修改字符数组中指定位置的字符。
3. 使用修改后的字符数组构造一个新的字符串。

```java
public class ModifyStringExample {
    public static void main(String[] args) {
        String original = "Hello";
        int index = 1; // 要修改的字符位置
        char newChar = 'a'; // 新字符
        
        // 将字符串转换为字符数组
        char[] charArray = original.toCharArray();
        
        // 修改指定位置的字符（注意索引从0开始）
        if (index >= 0 && index < charArray.length) {
            charArray[index] = newChar;
        }
        
        // 构造新的字符串
        String modified = new String(charArray);
        System.out.println("修改后的字符串：" + modified);
    }
}
```

输出结果：

```
修改后的字符串：Hallo
```

------

### 方法二：使用 `StringBuilder` 或 `StringBuffer`

`StringBuilder`（非线程安全）和 `StringBuffer`（线程安全）是可变的字符串类，可以直接修改其中的字符。

```java
public class ModifyStringBuilderExample {
    public static void main(String[] args) {
        String original = "Hello";
        int index = 1; // 要修改的字符位置
        char newChar = 'a'; // 新字符
        
        // 使用 StringBuilder 创建可变字符串
        StringBuilder sb = new StringBuilder(original);
        
        // 修改指定位置的字符
        if (index >= 0 && index < sb.length()) {
            sb.setCharAt(index, newChar);
        }
        
        // 将 StringBuilder 转换为字符串
        String modified = sb.toString();
        System.out.println("修改后的字符串：" + modified);
    }
}
```

输出结果同样为：

```
修改后的字符串：Hallo
```

------

### 总结

+ **不可变性**：Java 中的 `String` 是不可变的，因此无法直接修改字符串的某个字符。
+ **解决方法**：可以通过将字符串转换为 `char` 数组进行修改，或者使用 `StringBuilder`/`StringBuffer` 来操作可变字符串，然后再转换回 `String`。

这两种方法都能实现“修改”字符串中某个字符的效果，选择哪种方法取决于具体场景和需求。

## 更多常用方法



1. `substring(int beginIndex) 或 substring(int beginIndex, int endIndex)`
    返回字符串的子串，从`beginIndex`开始，到`endIndex`结束（不包括`endIndex`）。
    示例："Hello".substring(1, 4) 返回 "ell"。
2. `toLowerCase() 和 toUpperCase()`
    将字符串转换为全小写或全大写。
    示例："Hello".toLowerCase() 返回 "hello"；"Hello".toUpperCase() 返回 "HELLO"。
3. `equals(Object obj)** 和 **equalsIgnoreCase(String anotherString)`
    比较字符串内容是否相等，equalsIgnoreCase忽略大小写。
    示例："hello".equals("Hello") 返回 false；"hello".equalsIgnoreCase("Hello") 返回 true。
4. `contains(CharSequence s)`
    检查字符串是否包含指定的子串。
    示例："Hello World".contains("World") 返回 true。
5. `replace(char oldChar, char newChar)** 或 **replace(CharSequence target, CharSequence replacement)`
    替换字符串中的字符或子串。
    示例："Hello".replace('l', 'p') 返回 "Heppo"。
6. `trim()`
    移除字符串首尾的空白字符。
    示例："  Hello  ".trim() 返回 "Hello"。
7. `split(String regex*`
    根据正则表达式将字符串分割成字符串数组。
    示例："a,b,c".split(",") 返回 ["a", "b", "c"]。
8. `startsWith(String prefix) 和 endsWith(String suffix)`
    检查字符串是否以指定前缀开始或以指定后缀结束。
    示例："Hello".startsWith("He") 返回 true；"Hello".endsWith("lo") 返回 true。

这些方法在日常编程中非常实用，尤其是处理文本时。如果需要更详细的解释或示例，可以告诉我！