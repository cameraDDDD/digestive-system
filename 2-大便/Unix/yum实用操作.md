---
tags: [Unix]
date: 2026-07-29
source: ""
status: 大便
---

# yum使用操作



## 🔹 软件包管理

| 命令                  | 作用           | 备注                 |
| --------------------- | -------------- | -------------------- |
| `yum install <pkg>`   | 安装软件包     | 自动处理依赖         |
| `yum remove <pkg>`    | 卸载软件包     | 会提示需要删除的依赖 |
| `yum reinstall <pkg>` | 重新安装软件包 | 有问题时可修复       |
| `yum update <pkg>`    | 更新指定软件包 | 不写包名则更新全系统 |
| `yum downgrade <pkg>` | 降级软件包     | 回退到旧版本         |

------

## 🔹 查询操作

| 命令                   | 作用                          |
| ---------------------- | ----------------------------- |
| `yum list installed`   | 列出已安装的软件包            |
| `yum list available`   | 列出可安装的软件包            |
| `yum info <pkg>`       | 查看软件包详细信息            |
| `yum search <keyword>` | 按关键字搜索包                |
| `yum provides <file>`  | 查询某个命令/文件由哪个包提供 |
| `yum check-update`     | 检查可更新的软件包            |

------

## 🔹 软件包组管理

| 命令                             | 作用             |
| -------------------------------- | ---------------- |
| `yum group list`                 | 列出所有软件包组 |
| `yum group info "<groupname>"`   | 查看组详细信息   |
| `yum groupinstall "<groupname>"` | 安装一个软件包组 |
| `yum groupremove "<groupname>"`  | 移除一个软件包组 |

> 💡 软件包组就是把一堆相关的软件打包在一起，比如 `"Development Tools"` 就包含 `gcc`、`make`、`gdb` 等。

------


## 🔹 其他实用操作

| 命令                    | 作用                    |
| ----------------------- | ----------------------- |
| `yum history`           | 查看安装/卸载的历史记录 |
| `yum history undo <id>` | 撤销某次操作            |
| `yum history redo <id>` | 重做某次操作            |

------

📌 **记忆小技巧**：

+ `install / remove / update` → 软件安装管理
+ `list / info / search / provides` → 查询信息
+ `group*` → 包组操作
+ `clean / makecache` → 缓存操作

------

要不要我帮你画一张 **YUM 常用命令思维导图**，一眼就能看出分类？