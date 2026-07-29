---
tags: [java]
date: 2026-07-29
source: ""
status: 大便
---

> 错误: 缺少 JavaFX 运行时组件, 需要使用该组件来运行此应用程序

### 出现错误的原因

### 原因分析

#### 1. **JavaFX 从 JDK 中分离**

+ **历史背景**: 在 Java 8 及更早版本中，JavaFX 是 JDK 的一部分，内置于标准库中。你可以直接用 java 命令运行 JavaFX 程序，因为所有必要的类都在 JDK 的运行时环境中。
+ **Java 9 及以上**: 从 Java 9 开始，Java 引入了模块化系统（Java Platform Module System, JPMS）。到了 Java 11，JavaFX 被从 JDK 中移除，成为一个独立的开源项目（OpenJFX），由社区维护。
+ **结果**: 现在的 JDK（例如 Java 17）不再包含 JavaFX 的运行时组件。你需要单独引入 JavaFX 库（通过 Maven、Gradle 或手动下载 SDK）。

#### 2. **模块化系统的要求**

+ **JPMS 的作用**: Java 9 引入的模块化系统将代码组织成模块（module），每个模块都有明确的依赖关系。运行时，JVM 需要知道程序依赖哪些模块，并从哪里加载这些模块。

+ JavaFX 作为模块

  : 在 OpenJFX 中，JavaFX 被拆分成多个模块，例如：

  + javafx.controls（控件相关）
  + javafx.base（基础功能）
  + javafx.graphics（图形渲染）

+ **模块路径**: 当你使用 JavaFX 时，JVM 必须知道这些模块的位置（即 JAR 文件的路径），这通过 --module-path 参数指定。如果不指定，JVM 无法找到 JavaFX 的类，就会报错：“缺少 JavaFX 运行时组件”。

#### 3. **直接用 java 命令的问题**

+ 如果你尝试直接运行：

  bash

  CollapseWrapCopy

  `java com.example.MainApp`

  JVM 会：

  1. 查找 com.example.MainApp 类（假设已编译到 target/classes）。
  2. 发现它依赖 javafx.application.Application 等类。
  3. 在默认的 JDK 模块中找不到这些类（因为 JDK 不包含 JavaFX）。
  4. 报错：“缺少 JavaFX 运行时组件”。

+ **为什么需要手动指定模块路径**:

  + 你通过 Maven 添加了 javafx-controls 依赖，Maven 会下载这些 JAR 文件（例如 ~/.m2/repository/org/openjfx/javafx-controls/17.0.2/）。
  + 但 java 命令默认只加载 JDK 的内置模块，不会自动扫描 Maven 仓库或你的项目依赖。你需要通过 --module-path 告诉 JVM 去哪里找 JavaFX 的 JAR 文件，并用 --add-modules 指定需要的模块。

  正确的手动命令示例：

  bash

  CollapseWrapCopy

  `java --module-path ~/.m2/repository/org/openjfx/javafx-controls/17.0.2:~/.m2/repository/org/openjfx/javafx-base/17.0.2 --add-modules javafx.controls,javafx.base -cp target/classes com.example.MainApp`

### 解决方法

#### 运行`mvn javafx:run `命令

**理由**

这是来自maven的`javafx-maven-plugin`插件的一个命令

`javafx-maven-plugin`是一个专门为 JavaFX 设计的 Maven 插件。当你运行 

mvn javafx:run

 时，它会：

1. 自动解析 pom.xml 中的 JavaFX 依赖。
2. 构造正确的 --module-path，指向 Maven 仓库中的 JavaFX JAR 文件。
3. 添加必要的 --add-modules 参数。
4. 执行 java 命令，启动你的主类（例如 com.example.MainApp）。

+ **简化操作**: 这省去了手动指定路径的麻烦，确保运行时环境正确配置。

# 补充

为什么不能直接用 `java` 命令运行 JavaFX 程序，而需要手动指定 JavaFX 的模块路径，或者依赖 `mvn javafx:run` 来自动处理？这涉及到 Java 的模块化系统（JPMS）和 JavaFX 在现代 Java 中的独立性。让我详细解释原因。

---

  ### 原因分析

  #### 1. **JavaFX 从 JDK 中分离**
  - **历史背景**: 在 Java 8 及更早版本中，JavaFX 是 JDK 的一部分，内置于标准库中。你可以直接用 `java` 命令运行 JavaFX 程序，因为所有必要的类都在 JDK 的运行时环境中。
  - **Java 9 及以上**: 从 Java 9 开始，Java 引入了模块化系统（Java Platform Module System, JPMS）。到了 Java 11，JavaFX 被从 JDK 中移除，成为一个独立的开源项目（OpenJFX），由社区维护。
  - **结果**: 现在的 JDK（例如 Java 17）不再包含 JavaFX 的运行时组件。你需要单独引入 JavaFX 库（通过 Maven、Gradle 或手动下载 SDK）。

  #### 2. **模块化系统的要求**
  - **JPMS 的作用**: Java 9 引入的模块化系统将代码组织成模块（module），每个模块都有明确的依赖关系。运行时，JVM 需要知道程序依赖哪些模块，并从哪里加载这些模块。
  - **JavaFX 作为模块**: 在 OpenJFX 中，JavaFX 被拆分成多个模块，例如：
    - `javafx.controls`（控件相关）
    - `javafx.base`（基础功能）
    - `javafx.graphics`（图形渲染）
  - **模块路径**: 当你使用 JavaFX 时，JVM 必须知道这些模块的位置（即 JAR 文件的路径），这通过 `--module-path` 参数指定。如果不指定，JVM 无法找到 JavaFX 的类，就会报错：“缺少 JavaFX 运行时组件”。

  #### 3. **直接用 `java` 命令的问题**
  - 如果你尝试直接运行：
    ```bash
    java com.example.MainApp
    ```
    JVM 会：
    1. 查找 `com.example.MainApp` 类（假设已编译到 `target/classes`）。
    2. 发现它依赖 `javafx.application.Application` 等类。
    3. 在默认的 JDK 模块中找不到这些类（因为 JDK 不包含 JavaFX）。
    4. 报错：“缺少 JavaFX 运行时组件”。

  - **为什么需要手动指定模块路径**:
    - 你通过 Maven 添加了 `javafx-controls` 依赖，Maven 会下载这些 JAR 文件（例如 `~/.m2/repository/org/openjfx/javafx-controls/17.0.2/`）。
    - 但 `java` 命令默认只加载 JDK 的内置模块，不会自动扫描 Maven 仓库或你的项目依赖。你需要通过 `--module-path` 告诉 JVM 去哪里找 JavaFX 的 JAR 文件，并用 `--add-modules` 指定需要的模块。

    正确的手动命令示例：
    ```bash
    java --module-path ~/.m2/repository/org/openjfx/javafx-controls/17.0.2:~/.m2/repository/org/openjfx/javafx-base/17.0.2 --add-modules javafx.controls,javafx.base -cp target/classes com.example.MainApp
    ```

  #### 4. **`mvn javafx:run` 的作用**
  - **自动化处理**: `javafx-maven-plugin` 是一个专门为 JavaFX 设计的 Maven 插件。当你运行 `mvn javafx:run` 时，它会：
    1. 自动解析 `pom.xml` 中的 JavaFX 依赖。
    2. 构造正确的 `--module-path`，指向 Maven 仓库中的 JavaFX JAR 文件。
    3. 添加必要的 `--add-modules` 参数。
    4. 执行 `java` 命令，启动你的主类（例如 `com.example.MainApp`）。
  - **简化操作**: 这省去了手动指定路径的麻烦，确保运行时环境正确配置。

---

  ### 为什么不能像 Java 8 那样简单？
  - **Java 8**: JavaFX 是 JDK 的一部分，直接用 `java` 运行即可，因为所有类都在 JDK 的 `rt.jar` 中。
  - **Java 17**: JavaFX 是独立的外部库，JVM 不再默认加载。你需要显式告诉 JVM：
    - “我在用 JavaFX”（通过 `--add-modules`）。
    - “JavaFX 的库在哪里”（通过 `--module-path`）。

---

  ### 解决方法对比
  1. **直接用 `java` 命令**:
     - 需要手动指定模块路径和模块，例如：
       ```bash
       java --module-path /path/to/javafx-libs --add-modules javafx.controls,javafx.base -cp target/classes com.example.MainApp
       ```
     - 优点：灵活，可以独立于 Maven。
     - 缺点：命令复杂，路径需要手动维护。

  2. **用 `mvn javafx:run`**:
     - Maven 插件自动处理一切，只需确保 `pom.xml` 配置正确。
     - 优点：简单，适合 Maven 项目。
     - 缺点：依赖 Maven，无法脱离 `mvn` 运行。

  3. **使用带 JavaFX 的 JDK**:
     - 下载包含 JavaFX 的 JDK（例如 [Liberica JDK](https://bell-sw.com/pages/downloads/)），无需额外依赖或模块路径。
     - 优点：直接用 `java` 运行，像 Java 8 一样简单。
     - 缺点：不依赖 Maven，需手动管理 JDK。

---

  ### 总结
  不能直接用 `java` 命令运行 JavaFX 程序，是因为：
  1. JavaFX 已从 JDK 中移除，成为外部模块。
  2. 模块化系统要求显式指定模块路径和依赖。
  3. Maven 的 `javafx-maven-plugin` 通过自动化配置解决了这个问题，因此推荐用 `mvn javafx:run`。

  如果你想避免手动指定路径，又不想依赖 Maven，可以试试 Liberica JDK。如果还想深入探讨（例如如何打包成独立应用），随时告诉我！