---
name: organize
description: 整理知识系统中的笔记文件。根据笔记 YAML frontmatter 中的 status 和 tags 自动归类到正确的目录层级。当用户想要整理、归位、清理笔记文件结构时使用此 skill。
---

# 整理知识系统

根据笔记的 `status` 和 `tags` 自动归类文件到正确的目录。

## 执行步骤

### 1. 预览归类（dry-run）

```bash
python .scripts/categorize.py --full
```

此命令不会真正移动文件，仅预览。

### 2. 分析结果

如果没有文件需要移动：
- 直接报告"无需移动任何文件，合规检查通过"

如果有文件需要移动：
- 直接执行移动（无需用户确认）
- 运行合规检查
- 报告结果：实际移动的文件列表、被跳过文件及原因、检查结果

### 3. 执行移动

```bash
python .scripts/categorize.py --full --apply
```

### 4. 验证

```bash
python .scripts/check.py
```

### 5. 报告

向用户报告：
- 实际移动的文件数量
- 列出每个文件的源路径 -> 目标路径
- 被跳过的文件及原因（如果有）
- 检查结果是否通过

## 归类规则

- `status: 摄取` -> `0-摄取/`（扁平）
- `status: 呕吐` / `呕吐物` -> `3-呕吐物/`（扁平）
- `status: 消化` -> `1-消化/<tags[0]>/`
- `status: 大便` -> `2-大便/<tags[0]>/`

多标签文件只使用 `tags` 数组的第一个标签。
