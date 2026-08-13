---
tags: [小工具]
date: 2026-08-13
source: ["claude"]
status: 消化
---

# Ollama 命令详解

Ollama 是一个本地运行和管理大语言模型的工具，用法类似 Docker。下面介绍常用命令及具体示例。

---

## 1. ollama serve

启动 Ollama 服务。通常在后台运行，其他命令才能正常工作。

```bash
ollama serve
```

> 启动后服务默认监听 `localhost:11434`，保持终端运行即可。

---

## 2. ollama create

从 `Modelfile` 创建自定义模型。Modelfile 类似于 Dockerfile，用于定义模型的来源和参数，可以预设系统提示词。

## 3. ollama show

查看某个模型的详细信息，包括参数、架构、大小等。

```bash
ollama show llama3.2
```

**输出示例：**

```
  Model
    architecture        llama
    parameters          3.2B
    context length      131072
    embedding length    3072
    quantization        Q4_K_M
```

---

## 4. ollama run

运行指定模型，进入交互式对话模式，如果没有该模型，则会去仓库自动下载

```bash
ollama run qwen3.5:0.8b
```

---

## 5. ollama stop

停止一个正在运行的模型，释放显存和内存

```bash
ollama stop qwen3.5:0.8b
```

> 可以使用 `ollama ps` 先查看哪些模型在运行。

---

## 6. ollama pull

从 Ollama 官方仓库下载模型，速度还挺快的

```bash
ollama pull llama3.2
```

```bash
ollama pull qwen3.5:0.8b
```

> 模型名后可加 `:` 指定版本或参数量，如 `qwen3.5:0.8b` 表示 0.8B 参数版本

---

## 7. ollama push

将本地自定义模型推送到 Ollama 仓库（需先登录）

```bash
ollama push username/my-model
```

> 推送前需要先在 [ollama.com](https://ollama.com) 注册账号并创建模型命名空间

---

## 8. ollama list

列出本地已下载的所有模型

```bash
ollama list
```

**输出示例：**

```
NAME                    ID              SIZE      MODIFIED
llama3.2:latest         a80c4f17acd5    2.0 GB    2 days ago
qwen2.5:14b             7cdf5a0187d5    9.0 GB    5 days ago
my-coder:latest         3f4a2b1c9d8e    2.1 GB    1 hour ago
```

---

## 9. ollama ps

查看当前正在运行的模型进程

```bash
ollama ps
```

**输出示例：**

```
NAME            ID              SIZE      PROCESSOR    UNTIL
llama3.2:latest a80c4f17acd5    5.4 GB    100% GPU     4 minutes from now
```

> `UNTIL` 列显示模型何时会被自动卸载（空闲超时）

---

## 10. ollama cp

复制一个模型，创建副本并可以重命名

```bash
ollama cp llama3.2 my-backup
```

> 复制后的模型 `my-backup` 与原始模型完全独立，修改或删除互不影响

---

## 11. ollama rm

删除本地模型，释放磁盘空间

```bash
ollama rm llama3.2
```

**删除多个模型：**

```bash
ollama rm llama3.2 qwen2.5:14b
```

> 删除前建议先用 `ollama list` 确认模型名，删除后不可恢复

---

## 12. ollama help

查看某个命令的帮助信息

```bash
ollama help run
```

```bash
ollama help create
```

> 不带参数执行 `ollama help` 会列出所有可用命令的简要说明

---

## 常用组合示例

**快速体验一个模型：**

```bash
ollama pull llama3.2
ollama run llama3.2
```

**创建并运行自定义角色：**

```bash
ollama create translator -f ./Modelfile
ollama run translator
```

**清理不再使用的模型：**

```bash
ollama list
ollama rm old-model-name
```
