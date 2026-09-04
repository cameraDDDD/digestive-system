---
tags: [claude code]
date: 2026-07-29
source: ""
status: 大便
---

# Skills机制

> 如果一件事你每天做超过一次，就应该把它变成skill或command

## 快速开始

在.claude/skills/目录下创建一个文件夹，放一个SKILL.md，Claude就会根据上下文自动加载里面的指令

## 文件格式

SKILL.md文件包含两部分：**Frontmatter（元数据）** 和 **Markdown 正文（指令内容）**。

```
---
name: 技能名称                # 必填，简短且唯一
description: 技能的详细描述   # 必填，Claude 根据这个描述来判断何时自动调用该技能
version: 1.0.0              # 可选，版本号
---

# 这里是具体的系统提示词或指令
你可以在这里写下你希望 Claude 遵循的所有规则、代码风格、注意事项或参考示例。

例如：
- 编写代码时必须使用 TypeScript。
- 变量命名必须采用驼峰法。
- 每次回答前必须先列出实现步骤。
```

## 两种类型的Skills

知识型：告诉Claude这个项目里的事情应该怎么做，比如api规范，编码风格，项目约定。这类skill更像文档

**工作流型：告诉Claude遇到这种任务按什么步骤执行。有明确的步骤和检查点***

### 工作流型skill的关键配置

由于工作流型skill常常会执行有副作用的操作，常常在skill的元数据上加上一行

```markdown
---
disable-model-invocation:true 
---
```

表示该skill只能通过手动调用