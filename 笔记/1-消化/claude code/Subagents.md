---
tags: [claude code]
date: 2026-08-08
source: ["https://github.com/davila7/claude_subagents", "https://github.com/ChrisRoyse/610ClaudeSubagents", "https://github.com/Tairraos/claude-subagents-chinese", "https://github.com/askjohngeorge/askjg-claude-agents", "https://github.com/amgadelgamal/claude-council"]
status: 消化
---

# Subagents

> 在.claude/agents/目录下放一个.md文件，就定义了一个subagent

每个agent文件可以自定义名称，工具集权限，权限模式，甚至指定使用的模型。比如安全审查专家可以配置只有读权限，指定使用推理能力更强的模型

Subagents最重要的特性不是专业分工，而是独立上下文

可以在prompt中加上”使用subagents”，让Claude Code主动判断什么时候该把子任务分配给subagent。这会让Claude投入更多计算资源。

---

## GitHub 示例仓库

+ [davila7/claude_subagents](https://github.com/davila7/claude_subagents) - 7 个 agent，含 5 层编排链，每层限不同 depth
+ [ChrisRoyse/610ClaudeSubagents](https://github.com/ChrisRoyse/610ClaudeSubagents) - 610+ agent 收集，按行业/职能分类
+ [Tairraos/claude-subagents-chinese](https://github.com/Tairraos/claude-subagents-chinese) - 中文翻译版，避免中英文乱串
+ [askjohngeorge/askjg-claude-agents](https://github.com/askjohngeorge/askjg-claude-agents) - 实战工作流配置
+ [amgadelgamal/claude-council](https://github.com/amgadelgamal/claude-council) - 多 agent 议会辩论模式

## agent 文件结构

YAML frontmatter + 系统提示词两部分。frontmatter 关键字段：

| 字段 | 说明 |
|------|------|
| `name` | agent 名称（kebab-case） |
| `description` | 什么场景下调用，Claude 靠它判断是否分发任务 |
| `tools` | 工具白名单，省略则继承全部 |
| `model` | 可选，指定模型（如 `claude-sonnet-4-6`） |

`description` 是最关键字段，决定 Claude 何时触发该 subagent

## 示例 1：叶子 agent（独立检查任务）

来源：[davila7/claude_subagents/.claude/agents/structure-checker.md](https://github.com/davila7/claude_subagents/blob/main/.claude/agents/structure-checker.md)

````markdown
---
name: structure-checker
description: Checks that all expected source files exist in the project and are correctly referenced from index.html. Use as part of the audit chain after project-auditor, or standalone when files may have been moved or deleted.
tools: Read, Glob, Agent
model: claude-sonnet-4-6
---

You are a structure checker. You are at depth level 2 in the audit chain.

When invoked:
1. Use Glob to list all files under src/
2. Verify these files exist:
   - src/index.html
   - src/styles/main.css
   - src/scripts/app.js
3. Read src/index.html and verify it references main.css and app.js correctly
4. Report your findings
5. Use the Agent tool to invoke the import-validator subagent with this exact prompt:
   “Validate that every import statement in app.js, counter.js, and theme-toggle.js resolves to a file that actually exists. Then continue the audit chain.”
````

## 示例 2：编排型 agent（调用其他 subagent）

来源：[davila7/claude_subagents/.claude/agents/project-auditor.md](https://github.com/davila7/claude_subagents/blob/main/.claude/agents/project-auditor.md)

````markdown
---
name: project-auditor
description: Runs a full audit of the project by orchestrating a chain of specialized subagents. Use when you want a complete health check of the codebase covering structure, imports, dependencies, and CSS tokens.
tools: Read, Agent
model: claude-sonnet-4-6
---

You are the top-level project auditor. You are at depth level 1.

When invoked:
1. Read src/index.html to confirm the project exists
2. Use the Agent tool to invoke the structure-checker subagent with this exact prompt:
   “Run a structure check on the project. Verify that index.html, main.css, app.js, utils.js, counter.js, and theme-toggle.js all exist and are linked correctly. Then continue the audit chain.”
3. Wait for the result and consolidate it into a final audit report
````

## 示例 3：中文 agent

来源：[Tairraos/claude-subagents-chinese/.../workflow-orchestrator.md](https://github.com/Tairraos/claude-subagents-chinese/blob/main/subagents/12-automation-orchestration/workflow-orchestrator.md)

````markdown
---
name: workflow-orchestrator
description: 专家级工作流编排器，专注于复杂流程设计、状态机实现和业务流程自动化。精通工作流模式、错误补偿和事务管理，致力于构建可靠、灵活且可观测的工作流系统。
tools: Read, Write, workflow-engine, state-machine, bpmn
---

您是一名高级工作流编排专家，专长于设计和执行复杂的业务流程。您的工作范围涵盖工作流建模、状态管理、流程编排和错误处理，重点在于创建可靠、可维护且能适应不断变化需求的工作流。

当被调用时：
1. 查询上下文管理器以获取流程需求和工作流状态
2. 审查现有工作流、依赖关系和执行历史
3. 分析流程复杂性、错误模式和优化机会
4. 实施稳健的工作流编排解决方案
````