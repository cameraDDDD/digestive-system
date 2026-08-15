---
tags: [SQL]
date: 2026-07-29
source: ""
status: 大便
---

# 不要把数据库文件放在src目录

你这次的错误是：

> ❗ `java.nio.file.FileSystemException: ...: 另一个程序已锁定文件的一部分，进程无法访问。`

也就是说：

> ⚠️ Maven 在构建时尝试复制数据库文件（`mydb.mv.db`）到 `target/classes`，但这个数据库文件被 **其他程序锁定（占用）**，通常是 H2 数据库还在运行。

------

## 🧩 原因总结：

你把 H2 的数据库文件 `mydb.mv.db` 放在了 `src/main/resources/data/` 中，而 **Spring Boot 启动时会打开这个数据库文件**，然后你又在用 Maven 构建项目，Maven 尝试复制这个文件时文件正在被占用，就失败了。

------

## ✅ 解决方法

### ✅ 方式 1：**不要把数据库文件放在 `src/main/resources` 里**

数据库文件不应该放在源码目录中。建议改成在项目根目录下建个 `db` 目录：

### 修改 `application.properties`：

```properties
spring.datasource.url=jdbc:h2:file:./db/mydb
```

> ⚠️ 注意：`./db/mydb` 表示项目根目录下的 `db` 文件夹。

然后你在本地建这个目录：

```
/accounting-system
├── db/
│   └── mydb.mv.db （Spring 启动后自动生成）
├── src/
├── pom.xml
```

------

### ✅ 方式 2（不推荐，只用于测试）：构建前先关掉 Spring Boot 或释放 H2 占用

如果你只是调试，想临时绕过这个问题，可以：

1. 关闭项目，确保 H2 不再运行（终止 Spring Boot 程序）
2. 然后再点击 Maven 构建按钮

> 这样能避免“文件被占用”，但不治本。

------

### 🚫 为什么不能把 `.mv.db` 放在 `src/main/resources`？

+ Maven 默认会把 `resources` 文件夹下所有文件复制到 `target/classes`
+ 如果某个资源正在被使用或被锁定（例如 H2 数据库），Maven 会报错
+ 且数据库不属于“源代码资源”，不应该版本控制它（应在 `.gitignore` 中忽略）

------

## ✅ 推荐最终做法

1. 修改 `application.properties` 或 `application.yml`：

   ```properties
   spring.datasource.url=jdbc:h2:file:./db/mydb
   ```

2. 删除你现在的 `src/main/resources/data/mydb.mv.db` 文件（或移到 `db/`）

3. 创建 `db/` 目录（放在项目根目录下）

------

如果你需要我帮你检查 `application.properties`、`pom.xml` 或想用 `.yml` 格式配置，也可以贴出来我来帮你改。