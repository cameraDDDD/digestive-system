---
tags: [Unix]
date: 2026-07-29
source: ""
status: 大便
---

# Unix过滤器

> 待从Unix知识点中整理

## grep

### 选项

+ -i:忽略大小写

+ -c:统计数量

+ -l:将匹配模式所在的文件列出来,如

  ```shell
  grep Harly names oldnames newnames
  ```

+ Harly只包含在newnames中,所以输出为

  ```shell
  newnames
  ```

+ -L:与l选项相反,显示不包含匹配模式的文件

+ -w:只搜索完整的单词

+ -v:reverse相反,选取不包含指定模式的所有行

+ -x:只选取**完全**由搜索模式构成的**行**,如

  ```shell
  Kevin
  I'm Kevin
  Kevin's god
  ```

  -x搜索Kevin,则只匹配第一行

+ -r:在目录下的所有文件搜索

### 变体

grep有两个变体:fgrep和egrep

fgrep使用正则表达式,在老式计算机内存不足的情况下使用

egrep是grep程序的扩展版本,支持功能更强大的扩展正则表达式

```bash
# egrep等价于grep -e
```

## tee

tee命令把数据同时重定向到给定文件和屏幕上

常用于管道线分流,比如说想在查看who命令又的时把内容保存在文件里

```shell
who | tee status
```

tee命令的-a选项表示追加

```shell
who | tee -a status
```

## tac

使用cat的逆序tac,对文件各行进行反转后输出

```shell
tac file
```

如果想将各行的字符反转,使用

```shell
rev file
```

## head & tail

```shell
head -n 1 file
```

```shell
tail -n 1 file
```

很好理解,不做赘述

## colrm

colrm命令用来删除指定的列

```shell
colrm 1 2 < data
```

上例删除前两列

## fold

fold命令可以将长句拆成短句


```shell
fold -w40 file > folded-file
```

如果希望不分隔单词,使用**-s**选项,这样有些行会在40个字符之前截断

```shell
fold -s -w40 file > folded-file
```

## fmt

fmt程序用来将段落中的各行拼接在一起

```shell
fmt -w 50 file
```

行宽50对文本进行格式化

此外,**-u**选项使单词之间只有一个空格

fmt的**-s**选项(split only)用来拆分长行,功能和fold很像

## nl

nl命令在文本中插入行号,然后发送到标准输出

```shell
nl books
```

## cmp

cmp命令逐字节比较两个文件,如果没有输出,那两个文件就是相同的

```shell
cmp file1 file2
```

如果有不同,会输出第几行的第几个字节

## comm

comm程序一行一行比较有序的文本文件,并将相同和不同行显示出来,第一列输出为file1独有,第二列为file2独有,第三列为两个文件共有,这非常适合查看大文件之间的微小区别

```shell
comm file1 file2
```

可以使用选项-1,-2,-3分别抑制掉第一列,第二列,第三列输出

## diff

diff是一个更强大的命令,与cmp相似,在比较的两个文件相同时,diff不显示任何输出,**如果两个文件不同,diff在默认情况下将显示一组指示,如果遵循这些指示,可以把第一个文件修改为第二个文件**

这些指示的语法相当简洁,只使用三个单字符作为指示,c(change),d(delete),a(append).

```diff
1c1,2
< What a stupid son of bitch
---
> What a stupid sun of bitch
> Fucking dickless assholes
```

表示将第一个文件中的第一行替换为第二个文件中的第一和第二行

同理,1a2表示在第一个文件的第一行**之后**追加第二个文件的第二行

4d3表示删除第一个文件使得第二个文件可以在第三行及之前对其,通常可以忽略d后面的数字

diff还有许多选项,-i表示忽略大小写,-w忽略空白符,-b也忽略空白符,但是只是将多个空白符视为一个,-B选项忽略空白行,-q选项将diff变成cmp,-s选项使得在两个文件相同时输出提示而不是什么也没有

此外git上使用-u格式,看起来很不错

将diff换成sdiff(side by side diff)将会将两个文件之间的差异并排输出

比较文件和标准输入

```shell
diff - file.txt
```

## wc

```shell
wc poem
```

如果同时指定了不止一个文件,那么wc还显示统计总和

当使用选项时,wc只显示请求的数字:**-l**(行数),**-w**(统计单词),**-c**(统计字符)

此外还有**-L**选项,该选项显示输入中最长行的长度,在决定文件是否需要某种格式化时派得上用场

## cut

使用cut命令抽取指定列(与colrm相反)

```shell
who | cut -c 1-8
```

将who命令的1到8列发送到标准输出

除了按列抽取指定列,还可以通过指定定界符对**字段**进行抽取,-f指定定界符,-d指定定界符(缺省为Tab)

```shell
cut -f1,3-5 -d ":" /etc/passwd
```

## paste

使用paste命令组合多文件的数据列,默认将各字段以制表符分隔,如

```txt
f1:
kevin:bus:food
f2:
camera:shelter:fallout
```

```shell
paste -d ":" f1 f2 > f3
```

```f3
f1::f2
kevin:bus:food:camera:shelter:fallout
```

被组合的文件的行数应该相同

## expand

默认为8,使用expand -t将制表符转化为空格

```shell
expand -t 4 data > data-new
```

此时,制表位在1,5,9,13...上

-t还有一种使用方式

```shell
expand -t 7,15,21,56 data > data-new
```

此时,制表位在8,16,22,57上

## unexpand

使用unexpand程序将空格转化为制表符,unexpand就像是expand的逆过程,**不过在默认情况下,unexpand只转化行开头的空格**

默认将前8个空格转化为制表符

```shell'
unexpand -t 4 rough
```

可以用`cat -A`命令查看是否转化成功,制表符会显示为^I
