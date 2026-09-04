---
tags: [Unix]
date: 2026-07-29
source: ""
status: 大便
---

# vim快捷键

好的 👍 我帮你把 **Vim 的常用操作**整理一下，同时解释这些快捷键名字是怎么来的，这样你就能更容易记住。

------

## 一、Vim 的三种常见模式

1. **普通模式 (Normal mode)**：打开文件默认进入，用于移动、删除、复制等操作。
2. **插入模式 (Insert mode)**：输入文本，类似其他编辑器。
3. **命令模式 (Command-line mode)**：输入 `:` 进入，用来执行保存、退出、查找替换等命令。

------

## 二、常用操作 & 快捷键含义

### 1. 插入相关

+ `i` → **insert**，在光标前插入
+ `I` → **Insert** at line start，在行首插入
+ `a` → **append**，在光标后追加
+ `A` → **Append** at line end，在行尾追加
+ `o` → **open**，在下一行新开一行并进入插入模式
+ `O` → **Open** above，在上一行新开一行

👉 记忆法：
 `i` = 插入前，`a` = 插入后，`o` = 打开新行。

------

### 2. 移动光标

+ `h` → **left** (键盘上 H 在最左边)
+ `l` → **right** (L = Last → 右边)
+ `j` → **down** (J 像一根竖线往下)
+ `k` → **up** (K 在 J 上面)
+ `0` → 移动到行首 (**zero position**)
+ `^` → 行首第一个非空字符 (**caret symbol**)
+ `$` → 行尾 (**end of line**)

👉 记忆法：
 `hjkl` 就是方向键，常被称为 **Vim 的四向键**。

------

### 3. 删除/修改

+ `x` → **delete character** (想象 X 把字符“叉掉”)
+ `dd` → **delete line**
+ `dw` → **delete word**
+ `D` → 删除到行尾 (**Delete to end**)
+ `cw` → **change word**（删除并进入插入模式）
+ `cc` → **change line**（清空当前行并进入插入模式）

👉 记忆法：
 `d` = delete，`c` = change。

------

### 4. 复制粘贴

+ `yy` → **yank line**（复制当前行）
+ `yw` → **yank word**（复制单词）
+ `p` → **put**（在光标后粘贴）
+ `P` → **Put before**（在光标前粘贴）

👉 记忆法：
 `y` = yank = 抓取，`p` = put = 放。

------

### 5. 撤销/恢复

+ `u` → **undo**
+ `Ctrl + r` → **redo**

------

### 6. 查找与替换

+ `/word` → 向下查找 "word"
+ `?word` → 向上查找 "word"
+ `n` → next (下一个匹配)
+ `N` → Next (上一个匹配)
+ `:%s/old/new/g` → 全文替换 "old" → "new"
  + `%` = 全文
  + `s` = substitute
  + `g` = global

------

### 7. 保存与退出

+ `:w` → **write**（保存）
+ `:q` → **quit**（退出）
+ `:wq` → 保存并退出
+ `:q!` → 强制退出（不保存）
+ `:x` → 保存并退出（相当于 `:wq`）

------

## 三、总结记忆规律

1. **i/a/o** → 插入 (insert / append / open)
2. **hjkl** → 移动 (键盘位置)
3. **d/c/y/p** → 删除 (delete) / 修改 (change) / 复制 (yank) / 粘贴 (put)
4. **u / Ctrl+r** → 撤销 / 重做
5. **:w :q** → 保存 / 退出

------

要不要我帮你整理成一个 **Vim 常用操作 + 缩写解释的对照表**，这样你可以直接打印出来贴在旁边记？