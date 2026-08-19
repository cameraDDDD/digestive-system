---
tags: [小工具,python]
date: 2026-08-18
source: ["https://uv.oaix.tech/guides/projects/"]
status: 消化
---

# uv 项目管理指南

uv 支持管理 Python 项目，这些项目在 `pyproject.toml` 文件中定义其依赖项。

## 创建新项目

使用 `uv init` 命令创建新项目：

```bash
$ uv init hello-world
$ cd hello-world
```

或在当前目录初始化：

```bash
$ mkdir hello-world
$ cd hello-world
$ uv init
```

`uv init` 会创建一系列文件：

## 运行项目

```bash
$ uv run main.py
Hello from hello-world!
```

## 项目配置

### pyproject.toml

这是uv项目最重要的配置文件，包含项目元数据：
```toml
[project]
name = "hello-world"
version = "0.1.0"
description = "Add your description here"
readme = "README.md"
dependencies = []
```

### uv.lock

`uv.lock` 是一个跨平台锁文件，包含有关项目依赖项的精确信息。 与用于指定项目广泛需求的 `pyproject.toml` 不同，锁文件包含项目环境中安装的确切已解析版本。 此文件应纳入版本控制，以便在不同机器上实现一致且可复现的安装。

```txt
# pyproject.toml 只说：
requests>=2.28.0

# uv.lock 精确记录：
requests==2.31.0          # 就是这个版本
  urllib3==2.0.7          # requests 的依赖
  charset-normalizer==3.3.2  # requests 的依赖
  certifi==2024.2.2       # requests 的依赖
  idna==3.6               # requests 的依赖
```

## 管理依赖项

添加依赖项（会同时更新锁文件和项目环境）：
```bash
$ uv add requests
```

添加完依赖后，pyproject.toml 的 dependencies 项会多出该依赖的版本范围约束

```toml
[project]
name = "hello-world"
version = "0.1.0"
description = "Add your description here"
readme = "README.md"
authors = [
    { name = "cameraDD", email = "kevin1511249859@outlook.com" }
]
requires-python = ">=3.12"
dependencies = [
    "openai>=3.2.0",
]
```

指定版本或替代源：

```bash
$ # 指定版本约束
$ uv add 'requests==2.31.0'
```

移除包：
```bash
$ uv remove requests
```

升级包：
```bash
$ uv lock --upgrade-package requests
```

`--upgrade-package` 标志将尝试将指定的包更新到最新的兼容版本，同时保持锁文件其余部分不变。

## 运行命令

`uv run` 在项目虚拟环境中运行任意脚本或命令。每次调用前，uv 会验证锁文件与 `pyproject.toml` 同步，并验证环境与锁文件同步。

使用 flask 示例：
```bash
$ uv add flask
$ uv run -- flask run -p 3000
```

运行脚本：

example.py
```python
# 需要项目依赖项
import flask

print("hello world")
```

```bash
$ uv run example.py
```

手动激活虚拟环境方式：

Windows：
```powershell
PS> uv sync
PS> .venv\Scripts\activate
PS> flask run -p 3000
PS> python example.py
```

**注意**：默认情况下 `uv run` 不会从环境中移除多余的包。虚拟环境必须处于激活状态才能不使用 `uv run` 运行项目脚本。

## 构建分发包

`uv build` 用于构建源码分发包和 wheel：

```bash
$ uv build
$ ls dist/
hello-world-0.1.0-py3-none-any.whl
hello-world-0.1.0.tar.gz
```

构建产物默认放在 `dist/` 子目录中。
