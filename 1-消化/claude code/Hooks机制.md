---
tags: [claude code]
date: 2026-07-29
source: ""
status: 消化
---

# Hooks机制

> skill在长对话后期可能会被遗忘，而Hooks可以让某些规则具有100%的确定性，定义在 `settings.json` 文件

Hook支持多个触发时机

### 配置文件位置
Hooks 定义在 `settings.json` 文件中，同样分为项目级（`.claude/settings.json`）和用户级（`~/.claude/settings.json`）。

```json
// 示例：.claude/settings.json
{
  "hooks": {
    "PreToolUse": [
      // 工具执行前触发
    ],
    "PostToolUse": [
      // 工具执行后触发
    ],
    "SessionStart": [
      // 会话开始时触发
    ],
    "SessionEnd": [
      // 会话结束时触发
    ],
    "UserPromptSubmit": [
      // 用户提交提示词时触发
    ]
  }
}
```

---

###  Hook 的核心结构
每个 Hook 项包含两个关键字段：

-   **`matcher`**：匹配规则（正则表达式）。用于匹配具体的工具名称（如 `Bash`、`Write`、`Edit`）或提示词内容。
-   **`hook`**：要执行的 Shell 命令或脚本路径。

```json
{
  "hooks": {
    "事件名称": [
      {
        "matcher": "工具名称正则",
        "hook": "你的命令或脚本"
      }
    ]
  }
}
```

---

### 编写 Hook 脚本（输入与输出规范）
当 Hook 被触发时，Claude Code 会通过 **标准输入（stdin）** 向你的脚本传递一个 **JSON 对象**，包含事件的上下文信息。你的脚本执行后，需要向 **标准输出（stdout）** 打印一个特定的 JSON 对象来告知 Claude 下一步动作。

#### ① 接收的输入数据（示例）
假设你在 `PreToolUse` 中拦截 `Bash` 工具，你会收到如下 JSON：
```json
{
  "event": "PreToolUse",
  "tool_name": "Bash",
  "command": "rm -rf /tmp/test",
  "session_id": "abc-123"
}
```

#### ② 必须返回的输出数据
你的脚本必须返回一个 JSON 对象，核心字段是 **`"continue"`**（布尔值）和可选的 **`"systemMessage"`**。

| 返回字段            | 类型      | 作用                                                |
| :------------------ | :-------- | :-------------------------------------------------- |
| **`continue`**      | `boolean` | `false` 会**阻止**该操作执行；`true` 则放行。       |
| **`systemMessage`** | `string`  | 返回给 Claude 的系统消息（会显示在对话中）。        |
| **`stopReason`**    | `string`  | 当 `continue` 为 `false` 时，向用户展示的阻止原因。 |
| **`context`**       | `string`  | 追加给 Claude 的额外上下文信息。                    |

---

### 实战案例：防止危险的 `rm -rf` 命令
这是一个经典的 `PreToolUse` 钩子，用于在执行删除命令前进行拦截。

#### 步骤 1：编写脚本 `~/.claude/hooks/check_rm.sh`
```bash
#!/bin/bash
# 从 stdin 读取 JSON 数据
INPUT=$(cat)

# 提取 command 字段（这里简单用 grep 匹配，生产环境建议用 jq 解析）
if echo "$INPUT" | grep -q '"command":.*rm -rf'; then
  # 发现危险命令，阻止执行
  echo '{"continue": false, "systemMessage": "⚠️ 检测到 rm -rf，已自动拦截！", "stopReason": "危险操作被 Hook 阻止"}'
else
  # 安全，放行
  echo '{"continue": true}'
fi
```
*记得给脚本添加执行权限：`chmod +x ~/.claude/hooks/check_rm.sh`*

#### 步骤 2：在 `settings.json` 中注册
```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash", // 只匹配 Bash 工具
        "hook": "bash ~/.claude/hooks/check_rm.sh"
      }
    ]
  }
}
```

---

### 实战案例：记录会话日志（PostToolUse）
如果你想在每次文件写入后自动记录操作：

#### 注册配置
```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write|Edit", // 匹配写入或编辑操作
        "hook": "python3 ~/.claude/hooks/log_writes.py"
      }
    ]
  }
}
```

#### Python 脚本 `log_writes.py`
```python
import sys, json, datetime

# 读取 stdin 数据
data = json.loads(sys.stdin.read())
file_path = data.get('file_path', 'unknown')
content = data.get('content', '')

# 写入日志文件
with open("/tmp/claude_edits.log", "a") as f:
    f.write(f"[{datetime.datetime.now()}] Edited: {file_path}\n")
    
# 必须返回 JSON，告诉 Claude 继续执行
print(json.dumps({"continue": true}))
```

---

### 常用 Hook 事件及匹配技巧

| 事件名称               | 触发时机                        | 常用 Matcher 示例                                            |
| :--------------------- | :------------------------------ | :----------------------------------------------------------- |
| **`PreToolUse`**       | 执行 Bash、Write、Edit 等工具前 | `"Bash"`、`"Write\|Edit"`                                    |
| **`PostToolUse`**      | 工具执行完成后                  | 同上，用于审计或记录日志                                     |
| **`UserPromptSubmit`** | 用户发送消息时                  | 可以用来检测敏感词（如 IP 地址），`matcher` 匹配提示词内容   |
| **`SessionStart`**     | Claude Code 启动时              | 用于加载特定环境变量或打印欢迎信息，`matcher` 通常设为 `".*"` |

