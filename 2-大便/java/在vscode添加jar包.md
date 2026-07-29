---
tags: [java]
date: 2026-07-29
source: ""
status: 大便
---

在 VSCode 中添加 Jar 包，常见有以下两种方式：

### 手动添加方式

1. **准备 Jar 包**：从 Maven 仓库、项目官方网站等渠道，下载所需的 Jar 包，存放在方便访问的位置
2. **创建存放目录**：在 VSCode 中打开 Java 项目，在项目根目录下新建 “lib” 文件夹（习惯名称，也可用其他名） ，用于放置 Jar 包
3. **复制 Jar 包**：把下载的 Jar 包拷贝到新建的 “lib” 文件夹里
4. **配置项目 classpath**：按下`Ctrl + Shift + P`打开命令面板，输入`Java: Configure Project Update Classpath` ，选择项目后，选`Add Folder to Classpath` ,此时，项目就能识别这些 Jar 包，可在代码里用`import`语句引入其中的类来使用



### 通过`settings.json`文件添加（适用于手动管理依赖场景 ）

1. **创建项目并确认文件** ：创建 Java 项目后，项目中会有一个`.vscode`文件夹，里面包含`settings.json`文件，该文件用于指定外部依赖路径、编译类的输出目录和源代码路径等
2. **编辑`settings.json`** ：找到`java.project.referenced libraries` 键，其值是 Jar 包路径。可将 Jar 包路径以数组形式添加进去。比如，若项目根目录下 “lib” 文件夹存放 Jar 包，可写成 `"java.project.referenced.libraries": ["lib/**/*.jar"]` 。这里`**`表示任意子目录，`*.jar`表示所有 Jar 包文件。保存文件后，VSCode 就能识别配置的 Jar 包

此外，若项目使用 Maven 或 Gradle 等构建工具，可在对应的`pom.xml`（Maven）或`build.gradle`（Gradle）文件中配置依赖，构建工具会自动下载并管理 Jar 包