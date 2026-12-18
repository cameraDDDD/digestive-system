---
tags: [git]
date: 2026-12-16
source: ["gpt","https://git-scm.com/docs/git-worktree"]
status: 消化
---

# Git Worktree

> 你正在重构登录模块，改了十几个文件，其中一部分已经 `git add`，另一部分还没改完。这时线上出了问题，需要从 `main` 拉一个修复分支。怎样才能既拿到一份干净的代码，又保留眼前的工作现场？

在当前仓库里执行：

```bash
git worktree add -b fix/login ../app-fix main
```

这条命令的意思是：基于 `main` 分支创建一个名为 `fix/login` 的新分支，并在 `../app-fix` 目录下为它创建一个新的工作树

此外，还可以根据已存在的分支建立worktree

```bash
git worktree add ../app-fix fix/login
```

建立工作树后，原目录里的文件、暂存区和当前分支都保持原样。两个目录可以同时打开进行修改

## 一个仓库，多个工作树

[Git 官方手册：git-worktree](https://git-scm.com/docs/git-worktree#_description) 用一句话概括了worktree的用途：

> Manage multiple working trees attached to the same repository.

假设原来的项目目录叫 `app`，执行开头的命令后，目录结构大致如下：

```text
projects/
├── app/                 主工作树，当前分支 feature/login
│   ├── .git/            仓库数据和工作树管理信息
│   └── src/             正在重构，包含未提交的修改
└── app-fix/             链接工作树，当前分支 fix/login
    ├── .git             文本文件，指向仓库中的管理目录
    └── src/             从 main 的提交检出的代码
```

可以看到，新创建的目录并没有`.git/`目录，而是只有一个`.git`文件指向主仓库，告诉Git——当前目录只是一个worktree，对应的仓库管理数据在另一个地方

[Git 官方术语表](https://git-scm.com/docs/gitglossary#def_working_tree) 对 *working tree* 的定义是：

> The tree of actual checked out files.

说明working tree与分支的区别仅仅是多了磁盘文件。或者说分支记录代码历史走到了哪里，工作树提供编辑这份代码的地方，其它操作都差不多

| 内容 | 两个工作树之间的关系 | 实际影响 |
| --- | --- | --- |
| 工作目录中的文件 | 各自独立 | 在 `app` 改了文件，`app-fix` 不会跟着变 |
| 暂存区（index） | 各自独立 | 在 `app-fix` 执行 `git commit`，不会把 `app` 暂存的内容一起提交 |
| `HEAD` | 各自独立 | 两边可以分别检出不同分支或提交 |
| 提交对象、普通本地分支、标签 | 共享 | 在 `app-fix` 提交后，回到 `app` 就能查看 `fix/login` 的新提交，无需推送再拉取 |
| `stash` 列表 | 共享 | 两边的 `git stash list` 看到同一份列表，恢复前要确认选对了记录 |

## 场景一：重构到一半，临时修复线上问题

这正是 [Git 官方手册的 EXAMPLES](https://git-scm.com/docs/git-worktree#_examples) 采用的场景。手册描述的困难是：文件有新增、有移动、有删除。

在这个场景中，如果使用`git stash`传统做法，会有stash 冲突、切分支时被未提交改动阻挡、切回后忘了 pop的风险。官方给出的做法是：

> Instead, you create a temporary linked worktree to make the emergency fix, remove it when done, and then resume your earlier refactoring session.

下面是官方示例：

```bash
git worktree add -b emergency-fix ../temp master
pushd ../temp
# ... hack hack hack ...
git commit -a -m 'emergency fix for boss'
popd
git worktree remove ../temp
```

其中，`git commit -a`的作用是自动暂存所有**已跟踪**文件的修改，相当于 `git add -u`，不会加入未跟踪的新文件

要注意：

- `worktree remove`仅删除磁盘上的目录以及Git 内部 `.git/worktrees/temp` 的管理数据，但 `emergency-fix` 分支仍然存在，上面的那个紧急修复提交保留在仓库的修复分支里
- 之后可以在主工作树里 `git merge emergency-fix` 合并这个修复
- 分支的生命周期和 worktree 的生命周期是**解耦**的

## 场景二：同时开发两个功能

[官方手册](https://git-scm.com/docs/git-worktree#_description) 给了一个最短的例子，使我们能够快速新建一个worktree：

> For instance, `git worktree add ../hotfix` creates new branch `hotfix` and checks it out at path `../hotfix`.

```bash
git worktree add ../hotfix
```

当 `hotfix` 分支尚不存在、也没有匹配的远端分支时，Git 默认以当前 `HEAD` 为起点，用目录名作为新分支名

然后就可以在两个worktree上同时开发了

## 场景三：审查同事的代码，不打断自己的开发

假设同事推送了 `feature/payment` 分支。你想运行它的测试，但不打算在这个分支上提交代码，就可以根据远程仓库新建一个worktree：

```bash
git fetch origin
git worktree add --detach ../app-review origin/feature/payment
git -C ../app-review log -1
```

`--detach`（简写 `-d`）让新工作树的 `HEAD` 直接指向某个提交。

之后，可以在 `app-review` 中运行项目、修改代码做验证。

因为此时是分离状态，如果验证时发现问题，想保留自己的修复，需要在删除工作树前创建分支，即使已经在分离状态下提交过也适用：

```bash
git -C ../app-review switch -c fix/payment-review
```

新分支会指向当前提交。尚未提交的修改仍需正常执行 `git add` 和 `git commit`。

## 场景四：对照历史版本，定位回归问题

假设用户反馈某个页面在 `v1.2.0` 正常，在当前版本却显示异常。与其反复切换版本、重启服务，不如把旧版检出到旁边：

```bash
git worktree add -d ../app-old v1.2.0
```

接着在两个目录分别启动服务，例如当前版用 `3000` 端口，旧版用 `3001`git worktree add -d ../app-clean

注意，工作树只隔离各自目录内的文件。未跟踪的 `.env`、被忽略的 `node_modules` 需要另行准备

## 查看和清理工作树

先用 `git worktree list` 查看所有工作树。[官方输出示例](https://git-scm.com/docs/git-worktree#_list_output_format) 如下：

```text
/path/to/bare-source            (bare)
/path/to/linked-worktree        abcd1234 [master]
/path/to/other-linked-worktree  1234abc  (detached HEAD)
```

第一行是裸仓库，表示只有`.git/`目录而没有真正的文件。

后面两行依次显示目录、提交短哈希和检出状态：

+ `[master]` 表示位于分支上
+ `(detached HEAD)` 表示直接检出提交，不位于任何分支上，不能进行新的提交

以旧版本验证为例演示如何清理工作树，在主工作树执行：

```bash
# 先检查有没有需要保留的改动
git -C ../app-old status --short

# 确认可删除后，移除目录及其管理记录
git worktree remove ../app-old
```

默认情况下，存在已跟踪文件的修改或未跟踪文件时，Git 会拒绝移除。但是，**不要依赖这项检查**：被忽略的 `.env` 等文件可能不会出现在普通状态输出中，删除目录前要另行确认这些文件是否需要保存。

### 常用命令速查

以下命令是独立示例，不需要按顺序执行。

| 目的 | 命令 |
| --- | --- |
| 查看工作树及锁定、可清理的原因 | `git worktree list -v` |
| 从 `main` 创建新分支并检出 | `git worktree add -b fix/login ../app-fix main` |
| 检出已有本地分支 | `git worktree add ../app-fix fix/login` |
| 临时检出某个提交或标签 | `git worktree add -d ../app-old v1.2.0` |
| 移动链接工作树 | `git worktree move ../app-old ../app-v1` |
| 移除链接工作树，保留分支 | `git worktree remove ../app-fix` |
| 预览哪些失效管理记录会被清理 | `git worktree prune -n -v` |
| 清理符合过期条件的失效记录 | `git worktree prune -v` |
| 手动移动链接工作树后，从主工作树修复关联 | `git worktree repair ../新路径` |
| 防止移动硬盘离线时管理记录被清理 | `git worktree lock --reason "移动硬盘" ../app-usb` |
| 解除锁定 | `git worktree unlock ../app-usb` |

`remove`、`prune` 和 `repair` 的区别可以按目录的去向来记：**目录还在但不需要了，用 `remove`；目录已经手动删除，用 `prune` 清理记录；目录只是换了位置，用 `repair` 恢复关联。**

## 什么时候值得用 worktree？

如果只是临时让出当前目录，处理完马上回来，`git stash` 往往就够了。如果你需要两份代码同时存在，例如一边跑旧版测试一边改新版，或者希望保留一半已暂存、一半未暂存的工作现场，`git worktree` 更合适。如果连分支、远端配置和仓库数据也要相互独立，再考虑另做一次 `git clone`。
