---
tags: [claude code]
date: 2026-08-03
source: ["https://platform.kimi.com/docs/guide/claude-code-kimi"]
status: 大便
---

# Claude Code 配置文件

### 示例

```json
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://api.moonshot.cn/anthropic",
    "ANTHROPIC_AUTH_TOKEN": "YOUR_MOONSHOT_API_KEY",
    "ANTHROPIC_MODEL": "kimi-k3[1m]",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "kimi-k3[1m]",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "kimi-k3[1m]",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "kimi-k3[1m]",
    "ANTHROPIC_DEFAULT_FABLE_MODEL": "kimi-k3[1m]",
    "CLAUDE_CODE_SUBAGENT_MODEL": "kimi-k3[1m]",
    "CLAUDE_CODE_AUTO_COMPACT_WINDOW": "1048576",
    "CLAUDE_CODE_EFFORT_LEVEL": "max"
  }
}
```

### 配置项说明

Claude Code 内部会按场景使用不同档位的模型（主对话、后台摘要、子 Agent 等），只配置部分变量会让对应场景静默失败：

| 变量                                                         | 作用                                         | 不配置或配置错误的影响                                       |
| :----------------------------------------------------------- | :------------------------------------------- | :----------------------------------------------------------- |
| `ANTHROPIC_BASE_URL`                                         | 将模型请求转发到Anthropic 兼容端点           | 请求被发往 Anthropic 官方端点，鉴权失败                      |
| `ANTHROPIC_AUTH_TOKEN`                                       | 使用 API Key 鉴权                            | 返回 401 鉴权错误                                            |
| `ANTHROPIC_MODEL`                                            | 主对话使用的模型                             | 使用 Claude 默认模型名，Kimi 端点无法识别，报模型不存在错误  |
| `ANTHROPIC_DEFAULT_OPUS_MODEL` / `ANTHROPIC_DEFAULT_SONNET_MODEL` / `ANTHROPIC_DEFAULT_HAIKU_MODEL` / `ANTHROPIC_DEFAULT_FABLE_MODEL` | Claude Code 按任务档位选择模型时使用的模型名 | 对应档位的任务（如 haiku 档的后台标题生成、摘要）请求失败    |
| `CLAUDE_CODE_SUBAGENT_MODEL`                                 | 子 Agent 使用的模型                          | 子任务请求失败或效果明显变差                                 |
| `CLAUDE_CODE_AUTO_COMPACT_WINDOW`                            | 触发自动压缩上下文的窗口大小                 | 需与模型上下文一致：`kimi-k3` 为 1M（`1048576`），`kimi-k2.7-code` 为 256K（`262144`）；设置过小会过早压缩丢失上下文，过大则报上下文超限错误 |
| `CLAUDE_CODE_EFFORT_LEVEL`                                   | 控制 Claude Code 的推理强度                  | 设为 `max` 以获得最充分的推理；较低值可能在复杂任务上降低质量 |
