---
disable-model-invocation: true
name: organize
description: 整理知识系统中的笔记文件。先运行合规检查，再按检查结果用对应脚本修复问题，最后复检验证。当用户想要整理、归位、清理笔记文件结构时使用此 skill。
---

# 整理知识系统

以 `check.py` 的检查结果为驱动：先体检，发现哪类问题就用对应脚本修复，最后复检。

## 执行步骤

### 1. 合规检查

```bash
python .scripts/check.py
```

若未发现问题，直接向用户报告通过，流程结束。

### 2. 按建议修复

按检查报告中"可自动修复（按顺序执行）"列出的脚本**按顺序**执行（没出现的脚本不要执行）：

- `python .scripts/fix_commas.py` — 修复中文逗号
- `python .scripts/categorize.py` — 按 status/tags 归位文件，直接执行无需预览确认（个人项目，git 可恢复）
- `python .scripts/add_titles.py` — 补全缺失的一级标题
- `python .scripts/clean_empty_dirs.py` — 清理空目录（固定最后执行，归位文件可能产生新空目录）

"需手动处理"的问题不要动，留给用户决定。

### 3. 复检

再次执行：

```bash
python .scripts/check.py
```

### 4. 报告

向用户报告：

- 各修复脚本实际处理的内容（移动了哪些文件、补了哪些标题、删了哪些空目录等）
- 复检是否通过
- 剩余需手动处理的问题（如有），逐条列出

## 归类规则（categorize.py）

- `status: 摄取` -> `笔记/0-摄取/`（扁平）
- `status: 呕吐` -> `笔记/3-呕吐物/`（扁平）
- `status: 消化` -> `笔记/1-消化/<tags[0]>/`
- `status: 大便` -> `笔记/2-大便/<tags[0]>/`

多标签文件只使用 `tags` 数组的第一个标签。
