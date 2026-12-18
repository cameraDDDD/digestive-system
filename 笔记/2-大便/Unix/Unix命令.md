---
tags: [Unix]
date: 2026-07-29
source: ""
status: 大便
---

# Unix命令

> bash为主

## 命令执行与历史命令

### 一次输入多条命令

使用分号作为命令分隔符就可以在一行上输入多条命令

```shell
date; cal
```

在一行上输入所有命令让人一次考虑接下来的好几步行动,是更好地使用linux的一种方式

### 查看历史命令

可以按下上箭头(即`<UP>`键)得到之前输入过的命令,或者

```shell
fc -l
```

### 条件执行命令

&&表示命令成功时执行某条命令,||表示命令失败时执行某条命令

```shell
grep Herley people && sort people > contacts
```

表示people文件里有Herley单词时执行排序

```shell
update || echo "The update program failed"
```

表示update执行失败时打印错误信息

### 执行历史命令

```shell
fc -s # !!也有一样的效果
```

使用`fc -l`查看历史命令时，每个命令都有一个编号，可以使用`fc -s 24`这样的命令调取并执行历史命令

可以在执行前修改命令

```shell
fc -s pattern=replacement number
```

比如

```shell
datr # 这行会报错
fc -s r=e # 执行date命令
```

**bang**

`!`读作bang时 用来做 **历史命令展开 (history expansion)**

+ `!!` → 执行上一条命令
+ `!ls` → 执行最近一条以 `ls` 开头的命令
+ `!23` → 执行历史记录里第 23 条命令


## Shell环境

### 刷新bashrc

source命令的主要作用是：**在当前 Shell 环境中执行一个脚本文件的内容**，而不是启动一个新的子 Shell

```shell
source ~/.bashrc
```

### 设置别名

```shell
alias moo='cowsay 胡凯闻别卷了'
```

查看别名

```shell
alias ll
```

同时显示所有别名

```shell
alias
```

移除别名

```shell
unalias moo
```

如果不放入一个初始化文件(~/.bashrc)中,则这些命令只在当前shell生效

如果为原始命令创建别名,如`alias ls='ls --color=auto'`,当我们想要使用原始命令时,可以临时挂起别名

```shell
\ls
```

这样就告诉shell运行实际命令本身,而不是别名,ls的输出将不带有颜色

**一个有用的命令**

可以放入.bashrc中

```shell
alias del='fc -s ls=rm'
```

### 显示环境变量

```shell
env # 或printenv
```

### 显示shell变量

```shell
set
```

shell变量包括环境变量，可以搭配grep查看想要找的变量是否存在



### 添加新PATH(当前shell)

```shell
export PATH="$PATH:$HOME/bin"
```

### 在子shell中运行命令

将命令括在圆括号中

```shell
(cd ../spreadsheets; export DATA=statistics; calculate)
```

例子中spreadsheets是一个目录,执行完括号命令后,外层shell仍然停留在原来的目录

称圆括号中的这些目录为一个**编组**,使用编组和子shell的最常见的原因是防止cd命令影响当前shell



## 文件与目录操作

### 查看文件

```bash
less 文件名
```

按空格向下,按b向上,按h查看帮助,按q退出

### 统计目录中的子目录数量

```shell
ls -F /etc | grep -c "/"
```

### 划分文件

使用split命令来划分文件

假设data文件有50000行,使用

```shell
split data
```

这将创建50个新文件,每个文件有1000行(默认)

如果需要改变划分文件的行数,使用-l选项

```shell
split -l 5000 data
```

这样每个小文件就有5000行

如果不希望文件名以x开头,可以在命令末尾指定生成小文件的前缀

```shell
split -d data data
```

-d选项表示使用数字后缀,如data01而不是字母后缀xaa

### 快速创建一个小文件

```shell
cat > date
```

按下^D终止

### 切换到之前所在的目录

```shell
cd -
```

### 查看文件空白符

```shell
cat -A file
```

制表符将显示为^I,空格为空白

### 切换目录并把当前目录压入栈

切换目录

```shell
pushd /dir
```

可以通过这个命令快速返回之前的目录

```shell
popd
```

这是shell的内建命令

## 终端控制

### 注销

按下ctrl+d(如果设置了`set -o ignoreeof`则无效 )或者输入exit

### 锁定

> centOS里没有

```shell
lock
```

输入lock命令后,Unix将提示输入用于解锁的口令,之后Unix将冻结终端,直到再次输入口令(root口令也可以用于解锁)

默认情况下,lock将冻结终端15分钟,之后将自动解锁,如果希望替换默认值,可以

```shell
lock -120
```

锁定终端120分钟

### 切换终端

按下ctrl+alt+f3可以切换到文本终端,ctrl+alt+f1切换到桌面终端(Ubuntu中)

### 粘贴

按下鼠标中键即可粘贴

### 查看运行级别

```shell
runlevel
```

### 关机

关机有多种方式,可以将运行级别设置为0

```shell
sudo init 0
```

或者使用shutdown命令,可以指定多久后关机

```shell
sudo shutdown now
```

### 终止程序

intr信号

```shell
^C
```

或

quit信号

```shell
^\
```

### 暂停输出

可以按

```shell
^S
```

向计算机发送一个stop信号,让计算机把向屏幕的输出存储起来

按

```shell
^Q
```

发送start信号,剩下的输出将全部显示

### 键盘映射

显示所有键盘映射

```shell
stty -a
```

如果想要修改键盘映射,只需要键入 stty+信号名称+映射的键 即可,如

```shell
stty kill ^X
```

### 回车

```shell
^J
```



## 用户管理

### 视奸别人

查看登入用户列表

```shell
w
```

含义是**Who is doing what**



### 改变用户shell

```shell
chsh -s zsh camera
```

### 显示当前用户

```shell
whoami
```

### 显示全部在线用户

```shell
users
```

who命令同样也可以显示出已登入的所有用户,并且附带更多的信息

### 修改密码

```shell
passwd
```

### 切换用户

使用`su`命令来切换用户,其中

```shell
su camera
```

表示在原来的环境下,如kevin,以camera的名义工作,此时,当前shell被挂起,系统将为camera启动一个新shell,输入exit命令就可以结束当前shell,返回原来的shell

如果希望同时变换用户标识和环境,则需要在su命令后面加一个连字符`-`.注意,连字符的两边都要有一个空格

```shell
su - root
```

为了方便起见,如果su命令没有指定系统标识,那么默认的用户标识是root

```shell
su - 
su - root
```

上面的两个命令是等效的

sudo命令允许用户以另一个用户标识执行一些命令,默认是root

使用sudo以root用户标识执行命令时,系统将要求输入自己的口令(因此并不是所有用户都允许使用sudo命令)

为了方便起见,一旦正确输入了口令,就可以不必输入口令而运行sudo命令,一般持续五分钟

### 更改文件权限

更改当前用户对文件的权限

```shell
chmod 777 filename
```

### 创建新用户并添加sudo权限

```shell
sudo adduser hukaiwen
sudo passwd hukaiwen
sudo usermod -aG wheel hukaiwen
```

### 查看哪个用户的屌最大

```shell
who dick biggest
```



## 实用工具与辅助命令



### 启动计算器

```shell
bc
```

类似python,启动一个计算器,支持变量运算

### 查看程序位置

```shell
which 程序名
```

which让shell告诉用户,如果输入某条命令,将会运行哪个程序

### 查看命令类型

可以用type查看命令的类型,也可以知道命令是否为别名

```shell
type date time set ls
```

### 输出路径名的最后一部分

```shell
basename $SHELL # 输出bash
```

### 日期

```shell
date
```

### 日历

```shell
cal
```

### 进程替换

可以用来比较两个命令的输出,语法为
```shell
diff <(cmd1) <(cmd2)
```

作用是把命令的输出当作文件处理(不是重定向)



## 其它

### 查看系统信息

显示系统运行时间

```shell
uptime
```

查看计算机名称

```shell
hostname
```

查看系统名称

```shell
uname
```

如果要得到操作系统的更多的信息,可以使用-a选项

---

## 待整理

### 以root身份执行一段命令

在涉及重定向时,如`sudo cat > /var/www/html/index.html`命令会报错,因为虽然cat命令是以root身份执行的,但 `>` 重定向仍是普通用户的shell执行的,这时,可以用`sudo sh -c`包裹命令,如

```shell
sudo sh -c 'cat > /var/www/html/index.html'
```



### 获取域名的ip

```shell
dig +short math.stackexchange.com
```

或者使用host命令,它可以看作是dig命令的简化版本

```shell
host github.com
```



### 查看某个包是否安装

```shell
dnf list installed <包名>
```



















