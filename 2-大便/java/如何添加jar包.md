---
tags: [java]
date: 2026-07-29
source: ""
status: 大便
---

在 Java 中，`-classpath`（或 -cp）是运行 java 命令时指定的参数，它不会被持久化存储在 Java 中，通过 `-classpath`（或简写为 `-cp`）命令添加 JAR 包非常简单，只需要在运行 `java` 命令时将 JAR 文件的路径包含在类路径中即可。JVM 会根据指定的类路径查找所需的类文件和资源。以下是具体步骤和示例：

### 基本语法
```bash
java -classpath 路径1:路径2:路径3 主类名
```
- **路径**：可以是目录或 JAR 文件的路径，多个路径用分号 `;`（Windows）或冒号 `:`（Linux/macOS）分隔。
- **主类名**：程序入口类的全限定名（例如 `com.example.MyClass`）。

当添加 JAR 包时，只需将 JAR 文件的完整路径或相对路径添加到 `-classpath` 中。

---

### 示例

#### 1. 添加单个 JAR 包
假设你有一个 JAR 文件 `mylib.jar` 位于当前目录下，并且主类是 `com.example.MyClass`：
```bash
java -classpath mylib.jar com.example.MyClass
```
- 如果 JAR 文件在其他目录，例如 `/home/user/libs/mylib.jar`：
```bash
java -classpath /home/user/libs/mylib.jar com.example.MyClass
```

#### 2. 添加多个 JAR 包
如果程序依赖多个 JAR 文件，例如 `mylib1.jar` 和 `mylib2.jar`，可以用分隔符连接：
- **Linux/macOS**：
```bash
java -classpath lib/mylib1.jar:lib/mylib2.jar com.example.MyClass
```
- **Windows**：
```bash
java -classpath lib/mylib1.jar;lib/mylib2.jar com.example.MyClass
```

#### 3. 包含当前目录和 JAR 包
如果主类所在的 `.class` 文件在当前目录（`.`），同时需要依赖 JAR 包：
- **Linux/macOS**：
```bash
java -classpath .:lib/mylib.jar com.example.MyClass
```
- **Windows**：
```bash
java -classpath .;lib/mylib.jar com.example.MyClass
```

#### 4. 使用通配符添加多个 JAR 包
Java 6 及以上版本支持使用 `*` 通配符一次性包含某个目录下的所有 JAR 文件。例如，`lib` 目录下有多个 JAR 文件：
```bash
java -classpath "lib/*" com.example.MyClass
```
- 注意：通配符 `*` 只匹配指定目录中的 `.jar` 文件，不包括子目录。
- 在 Windows 和 Linux/macOS 上，通配符语法一致，但需要用引号括起来，避免 shell 解析问题。

#### 5. 混合目录、JAR 文件和通配符
假设主类在 `bin` 目录下，依赖 `lib` 目录下的所有 JAR 文件和一个额外的 `extra.jar`：
- **Linux/macOS**：
```bash
java -classpath bin:lib/*:extra.jar com.example.MyClass
```
- **Windows**：
```bash
java -classpath bin;lib/*;extra.jar com.example.MyClass
```

---

### 注意事项
1. **路径分隔符**：
   - Windows 使用 `;` 分隔多个路径。
   - Linux/macOS 使用 `:` 分隔多个路径。
2. **全限定名**：
   主类必须使用全限定名（包括包名），否则会报错 `Error: Could not find or load main class`。
3. **JAR 文件的正确性**：
   确保 JAR 文件包含所需的类，并且路径拼写正确。如果 JAR 文件损坏或路径错误，会抛出 `NoClassDefFoundError` 或类似异常。
4. **与 `-jar` 的冲突**：
   如果使用 `java -jar myapp.jar` 运行程序，`-classpath` 会被忽略。此时类路径由 JAR 文件中的 `MANIFEST.MF` 文件决定。
5. **验证添加**：
   你可以在程序中打印 `System.getProperty("java.class.path")` 来确认类路径是否正确包含了 JAR 包。

示例验证代码：
```java
public class Main {
    public static void main(String[] args) {
        System.out.println("Classpath: " + System.getProperty("java.class.path"));
    }
}
```

运行：
```bash
java -classpath "lib/*" Main
```
输出示例：
```
Classpath: lib/mylib1.jar:lib/mylib2.jar
```

---

### 总结
通过 `-classpath` 添加 JAR 包，只需在命令中指定 JAR 文件的路径，多个 JAR 文件用适当的分隔符连接即可。如果需要加载大量 JAR 文件，通配符 `*` 是非常方便的选择。确保路径正确、主类名无误，就能顺利运行程序。