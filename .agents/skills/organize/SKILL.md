---
name: organize
description: 整理知识系统中的笔记文件。根据笔记 YAML frontmatter 中的 status 和 tags 自动归类到正确的目录层级。当用户想要整理、归位、清理笔记文件结构时使用此 skill。
disable-model-invocation:true #
---

# 整理知识系统

根据笔记的 `status` 和 `tags` 自动归类文件到正确的目录。

## 执行步骤

### 1. 替换中文逗号

```bash
python .scripts/fix_commas.py
```

将 frontmatter 中 tags 的中文逗号 `，` 替换为英文逗号 `, `，默默替换即可，无需特意告诉用户。

### 2. 执行归类

```bash
python .scripts/categorize.py
```

直接执行移动，无需预览确认（个人项目，git 可恢复）。

### 3. 验证

```bash
python .scripts/check.py
```

### 4. 报告

向用户报告：
- 实际移动的文件数量
- 列出每个文件的源路径 -> 目标路径
- 被跳过的文件及原因（如果有）
- 检查结果是否通过

## 归类规则

- `status: 摄取` -> `0-摄取/`（扁平）
- `status: 呕吐` -> `3-呕吐物/`（扁平）
- `status: 消化` -> `1-消化/<tags[0]>/`
- `status: 大便` -> `2-大便/<tags[0]>/`

多标签文件只使用 `tags` 数组的第一个标签。
