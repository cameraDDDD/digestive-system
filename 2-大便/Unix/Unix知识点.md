---
tags: [Unix]
date: 2026-07-29
source: ""
status: 大便
---

# Unix知识点

## Unix命令语法规则

1. 方括号中的项是可选的
2. 不在方括号的项是必选项,必须作为命令的一部分输入
3. 黑体字必须按原样准确输入
4. 斜体字必须用适当的值代替
5. 后面接省略号(...)的参数可以重复任意多次

6. 如果一个单独的选项和一个参数组合在一起,那么该选项和参数必须同时使用
7. 由|分开的两个或多个项,表示可以从这个列表中选择一个项

例

who [-abdHilmpqrstTu] [*file* | *arg1* *arg2*]

表示who命令必须要有file参数,或者*arg1* *arg2*两个参数

## 命令提示符

普通用户在Bash和Koen Shell中是**`$`**

超级管理员是**`#`**

对于Bash,命令提示符是一个名为PS1的环境变量,可以通过改变PS1的值把提示符变成彩色的

```shell
export PS1='export PS1='\[\e[32m\]\u@\h:\[\e[34m\]\w \$\[\e[0m\] ' 
```



## 大小写字母

Unix区分大小写字母(Windows不区分大小写字母)

## 擦除

当我们按下backspace键时,实际上是向系统发送了一个erase信号,意为删除最后一个字符,键入`^H`也能达到一样的效果

类似的,按下`^W`发送werase信号,可以擦除最后一个单词

按下`^U`发送kill信号,该信号告诉计算机删除整行

## 位置符号

用户目录:~

根目录:/

当前目录:.

上一级目录:..

## 使用man

在使用man命令学习其它命令时,可以键入!,然后输入一条shell命令并回车,shell将跳出运行这个命令,

命令结束后,按下enter键可以回到man程序中

如

```shell
!date<return>
```

此外,谷歌上也可以用man查找命令的用法

## foo,bar和foobar

有两个意义非凡的单词,用作通用标识符

当希望引用一个没有名称的东西时,就可以称它为"foo",

当希望引用两个没有名称的东西时,可以称它们为"foo"和"bar"

## -选项和--选项

-短选项是Unix时代就存在的,所有的选项只有一个字母

```shell
ls -help
```

将被解释为四个独立的选项: -h, -e, -l, -p

--长选项是GNU的扩展,长选项可以用等号后跟参数,这样看起来更直观

```shell
git commit -m "msg"       # 短选项
git commit --message="msg" # 长选项
```

提一嘴,-读作dash,较老的人(20世纪90年代中期学的Unix)可能读作minus

## 变量

环境变量并不是真正的全局变量，因为子进程对环境变量的修改并不能传回父进程

使用export将一个变量**导出**到环境中

```shell
export A
```

在Bash中，不管变量是不是环境变量，变量标识符都要大写

两个有趣的环境变量：RANDOM(0到32767之间的随机数)，SECONDS(当前shell的运行时间)



## 字符转义

在 Linux中，单引号和双引号都可以用来包裹字符串，单引号中的内容会被**完全保留**，不会被解释为变量、命令或转义符

```shell
echo '$SHELL' '\\&'
```

输出

```shell
$SHELL \\&
```

双引号中的内容可以包含变量、命令替换和部分转义字符，保留部分元字符的含义（$,\,`）

```shell
echo "$SHELL" "\\&"
```

输出

```shell
/bin/bash \&
```

所以，称单引号为强转义，双引号为弱转义，更强的是反斜线，它能引用所有元字符（甚至新行字符）

```shell
[camera@aliyun ~]$ echo This is a very very, long \
> line that goes on and on for a\
> very, very long time.
This is a very very, long line that goes on and on for avery, very long time.
```

上面的例子中，换行符将被忽略，因为被转义了

## 命令替换

命令替换允许在一条命令中嵌入令一条命令

```shell
echo "The time and date are `date`"
```

写法是将要嵌入的命令用**反引号**包裹,更先进的写法是使用$( ... )

```shell
echo "The time and date are $(date)"
```



## 自动补全

Bash除了可以对命令和文件名进行补全，还支持变量补全、用户标识补全、主机名补全

变量补全：

```shell
echo $H<Tab><Tab>
```

显示以H开头的全部变量，询问你要echo哪一个

像变量以$开头就可以自动补全一样，用户标识以~开头，主机名以@开头



## 重定向标准输出

如果希望将命令的输出写入到文件中,在命令的后面加上>字符

```shell
cowsay "What a sexy mother fucker" > moo.txt
```

如果目录里没有moo.txt文件,则shell将自动创建这个文件

如果这个文件已存在,那么它的内容将被替换

---

如果不希望丢失文件中的内容,可以使用>>,这样会将新数据追加到这个文件的尾部

```shell
echo "test" >> none
```

在Bash中,如果>>后面的文件不存在,同样也会被shell创建出来



## 重定向标准输入

为了排序一个文件中的数据,使用<把标准输入重定向

```shell
sort < file
```

可以通过同时重定向标准输入和输出将排序完的数据放入另一个文件

```shell
sort < file1 > file2
```

注意,**不能**这样写

```shell
sort < file > file
```

看似把一个文件中的内容处理完放回去,实际上,分为2步

1. sort将file中的内容作为标准输入
2. 然后又以 `>` 打开同一个文件作为标准输出

但是,由于>是覆盖写入,它会在命令开始执行前**清空文件内容！**

可以改成这样

```shell
sort file > tmp && mv tmp file
```

## 文件描述符

在Unix进程中,每个输入源和输出目标都由一个唯一的数字标识,默认的文件描述符是0:标准输入,1:标准输出,2:标准错误,注意,文件描述符始终在重定向符前,可以理解为作为重定向符的修饰

将标准错误重定向到文件中

```shell
ls /not/exist 2> err
```

重定向标准输入的语法实际上是

```shell
cowsay 0< err
```

0可以省略

同一个命令可以使用不指一个重定向,

```shell
sort 0< data 1> res 2> err
```

使用n>&m可以把,n标识的输出指向m标识的输出,如

```shell
python3 -m http.server 8001 > log.txt 2>&1
```

表示将标准错误重定向到标准输出,也就是log.txt

如果希望执行某个命令,但又不希望在屏幕上显示输出结果,那么可以将输出重定向到 /dev/null

```
cowsay "moo" > /dev/null
```

/dev/null 是一个特殊的文件,写入到它的内容都会被丢弃

对于Bash,可以使用&>或>&同时重定向标准输出和标准错误

```bash
sort &> output
```

可以在管道线中使用文件描述符合并标准输出和标准错误

```shell
ls -l file1 file2 2>&1 | sort
```



## 小知识

+ 当前目录不在PATH中，因此执行脚本要./file.sh，这是因为防止恶意文件伪装成命令执行，例如有恶意文件名叫ls
+ Unix默认每隔8个字符有一个制表位
