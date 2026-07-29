---
tags: [markdown]
date: 2026-07-29
source: ""
status: 大便
---



# Markdown 进阶语法

[toc]

[官方文档](https://markdown.com.cn/extended-syntax/task-lists.html)

## 表格

要添加表，请使用三个或多个连字符（`---`）创建每列的标题，并使用管道（`|`）分隔每列。您可以选择在表的任一端添加管道。

像这样|---|---|---|（PS：连字符只需三个以上即可，会自动对齐）

| 表格 | 表格 | 还是他妈的表格 |
| ---- | ---- | -------------- |
|      |      |                |

**Tip:** 使用连字符和管道创建表可能很麻烦。为了加快该过程，可以使用[Markdown Tables Generator](https://www.tablesgenerator.com/markdown_tables)。使用图形界面构建表，然后将生成的Markdown格式的文本复制到文件中。

## 任务列表

任务列表是对列表的拓展，在列表的开头插入中间有空格的方括号即可

```text
- [ ] 写任务列表语法
```

- [ ] 写任务列表语法

要给任务列表打勾，就在方括号中间放x

```
- [x] 写任务列表语法
```

- [x] 写任务列表语法

  

## 脚注[^这是一个脚注]

要创建脚注，只需在任意地方键入`[^要注明的文本]`，然后进行注释如下：


[^这是一个脚注]:这不仅仅是一个脚注，它注入了`hkw`的感情，`hkw`认为这是这篇笔记的一个大亮点，不仅举了一个例子，还生动简洁地说明了脚注的用法。



## 区块

也有人叫引用

>就这样写
>
>> 二级引用
>>
>> 
>
>一级区块
>
>看起来挺吊的,不知道有什么用



## 链接

链接最基础的使用方法如下：

```
[链接名称](链接地址)
```

### 链接到标题 

typora自动为每个标题打上了锚点，用#标题名表示

```
### 一个标题
相当于
<h3 id="一个标题">一个标题</h3>
```

可以通过`[](#标题)`[链接到标题](#链接到标题)，也可以链接到别的markdown里的标题如[跳](C语言函数库.md#读取字符串)~~有时不太灵敏~~




## 图片

Markdown 图片语法格式如下：

```
![alt 属性文本](图片地址)

![alt 属性文本](图片地址 "可选标题")
```

- 开头一个感叹号 !
- 接着一个方括号，里面放上图片的替代文字
- 接着一个普通括号，里面放上图片的网址，最后还可以用引号包住并加上选择性的 'title' 属性的文字。

使用实例：

```
![RUNOOB 图标](https://static.jyshare.com/images/runoob-logo.png)

![RUNOOB 图标](https://static.jyshare.com/images/runoob-logo.png "RUNOOB")
```
有标题(不推荐,会挡住图片)

![RUNOOB 图标](https://static.jyshare.com/images/runoob-logo.png "RUNOOB")



无标题

![RUNOOB 图标](https://static.jyshare.com/images/runoob-logo.png)

### 指定图片大小

Markdown 还没有办法指定图片的高度与宽度，如果你需要的话，你可以使用普通的 <img> 标签。

```
<img src="https://static.jyshare.com/images/runoob-logo.png" width="50%">
```

<img src="https://static.jyshare.com/images/runoob-logo.png" width="10%">





## HTML标签

不在 Markdown 涵盖范围之内的标签，都可以直接在文档里面用 HTML 撰写。

目前支持的 HTML 元素有：`<kbd> <b> <i> <em> <sup> <sub> <br>`等 ，如：

<kbd>win</kbd>+<kbd>r</kbd>+<kbd>g</kbd>=关机  

<h1 style="color: blueviolet;font-size: 60px;">欢迎来到王者荣耀</h1>

### <a id="1">跳</a>转

使用`<a>`标签实现

+ 首先需要在目标位置定义一个锚点。可以使用`<a>`标签的`id`属性来定义锚点。例如，在 HTML 文档中有一个部分是关于产品介绍的，你可以在这个部分的开头添加一个锚点：`<a id="1"></a>`。

+ 然后，在文档的其他地方使用`<a>`标签来创建指向这个锚点的链接。例如：`<a href="#1">跳转</a>`。当用户点击 “跳转” 时(同时按住<kbd>ctrl</kbd>)，页面会自动滚动到`id`为 “1” 的位置。没有 ***#*** 的话，则表示跳到本目录文件名为`1`的文件。

<a href="#1">跳转</a>

### 视频

使用`<video>`标签实现

+ `<video>` 标签用于定义视频内容。
+ `width` 和 `height` 属性设置视频的尺寸。
+ `controls` 属性添加播放、暂停和音量控件。
+ `<source>` 标签指定视频文件的路径和格式。你可以添加多个 `<source>` 标签来提供不同格式的视频文件，以便在不同浏览器中兼容。
+ 文本“Your browser does not support the video tag.”会在不支持 `<video>` 标签的浏览器中显示

<video width="640" height="360" controls>
  <source src="V:\camera\video\打球视频\2月2日险胜.mp4" type="video/mp4">
  Your browser does not support the video tag.
</video>






## 公式

语法不会

- `$...$` 或者 `\(...\)` 中的数学表达式将会在行内显示。
- `$$...$$` 或者 `\[...\]` 或者 ````math` 中的数学表达式将会在块内显示。


$$
\begin{Bmatrix}
   a & b \\
   c & d
\end{Bmatrix}
$$

## [流程图](mermaid语法.md)



在Typora的导出里,选择图片,流程图会分别单独以`png`格式导出


**1、横向流程图源码格式：**

````
```mermaid
graph LR
A[方形] -->B(圆角)
    B --> C{条件a}
    C -->|a=1| D[结果1]
    C -->|a=2| E[结果2]
    F[横向流程图]
```
````
```mermaid
graph LR
A[方形] -->B(圆角)
    B --> C{条件a}
    C -->|a=1| D[结果1]
    C -->|a=2| E[结果2]
    F[横向流程图]
```

**2、竖向流程图源码格式：**

````
```mermaid
graph TD
A[方形] --> B(圆角)
    B --> C{条件a}
    C --> |a=1| D[结果1]
    C --> |a=2| E[结果2]
    F[竖向流程图]
```
````
```mermaid
graph TD
A[方形] --> B(圆角)
    B --> C{条件a}
    C --> |a=1| D[结果1]
    C --> |a=2| E[结果2]
    F[竖向流程图]
```
**3、标准流程图源码格式：**

````
```flow
st=>start: 开始框
op=>operation: 处理框
cond=>condition: 判断框(是或否?)
sub1=>subroutine: 子流程
io=>inputoutput: 输入输出框
e=>end: 结束框
st->op->cond
cond(yes)->io->e
cond(no)->sub1(right)->op
```
````
```flow
st=>start: 开始框
op=>operation: 处理框
cond=>condition: 判断框(是或否?)
sub1=>subroutine: 子流程
io=>inputoutput: 输入输出框
e=>end: 结束框
st->op->cond
cond(yes)->io->e
cond(no)->sub1(right)->op
```
**4、标准流程图源码格式（横向）：**

````
```flow
st=>start: 开始框
op=>operation: 处理框
cond=>condition: 判断框(是或否?)
sub1=>subroutine: 子流程
io=>inputoutput: 输入输出框
e=>end: 结束框
st(right)->op(right)->cond
cond(yes)->io(bottom)->e
cond(no)->sub1(right)->op
```
````
```flow
st=>start: 开始框
op=>operation: 处理框
cond=>condition: 判断框(是或否?)
sub1=>subroutine: 子流程
io=>inputoutput: 输入输出框
e=>end: 结束框
st(right)->op(right)->cond
cond(yes)->io(bottom)->e
cond(no)->sub1(right)->op
```


**5、UML时序图源码样例：**

````
```sequence
对象A->对象B: 对象B你好吗?（请求）
Note right of 对象B: 对象B的描述
Note left of 对象A: 对象A的描述(提示)
对象B-->对象A: 我很好(响应)
对象A->对象B: 你真的好吗？
```
````
```sequence
对象A->对象B: 对象B你好吗?（请求）
Note right of 对象B: 对象B的描述
Note left of 对象A: 对象A的描述(提示)
对象B-->对象A: 我很好(响应)
对象A->对象B: 你真的好吗？
```
**6、UML时序图源码复杂样例：**

````
```sequence
Title: 标题：复杂使用
对象A->对象B: 对象B你好吗?（请求）
Note right of 对象B: 对象B的描述
Note left of 对象A: 对象A的描述(提示)
对象B-->对象A: 我很好(响应)
对象B->小三: 你好吗
小三-->>对象A: 对象B找我了
对象A->对象B: 你真的好吗？
Note over 小三,对象B: 我们是朋友
participant C
Note right of C: 没人陪我玩
```
````
```sequence
Title: 标题：复杂使用
对象A->对象B: 对象B你好吗?（请求）
Note right of 对象B: 对象B的描述
Note left of 对象A: 对象A的描述(提示)
对象B-->对象A: 我很好(响应)
对象B->小三: 你好吗
小三-->>对象A: 对象B找我了
对象A->对象B: 你真的好吗？
Note over 小三,对象B: 我们是朋友
participant C
Note right of C: 没人陪我玩
```
**7、UML标准时序图样例：**

````
```mermaid
%% 时序图例子,-> 直线，-->虚线，->>实线箭头
  sequenceDiagram
    participant 张三
    participant 李四
    张三->王五: 王五你好吗？
    loop 健康检查
        王五->王五: 与疾病战斗
    end
    Note right of 王五: 合理 食物 <br/>看医生...
    李四-->>张三: 很好!
    王五->李四: 你怎么样?
    李四-->王五: 很好!
```
````
```mermaid
%% 时序图例子,-> 直线，-->虚线，->>实线箭头
  sequenceDiagram
    participant 张三
    participant 李四
    张三->王五: 王五你好吗？
    loop 健康检查
        王五->王五: 与疾病战斗
    end
    Note right of 王五: 合理 食物 <br/>看医生...
    李四-->>张三: 很好!
    王五->李四: 你怎么样?
    李四-->王五: 很好!
```
**8、甘特图样例：**

````
```mermaid
%% 语法示例
        gantt
        dateFormat  YYYY-MM-DD
        title 软件开发甘特图
        section 设计
        需求                      :done,    des1, 2014-01-06,2014-01-08
        原型                      :active,  des2, 2014-01-09, 3d
        UI设计                     :         des3, after des2, 5d
    未来任务                     :         des4, after des3, 5d
        section 开发
        学习准备理解需求                      :crit, done, 2014-01-06,24h
        设计框架                             :crit, done, after des2, 2d
        开发                                 :crit, active, 3d
        未来任务                              :crit, 5d
        耍                                   :2d
        section 测试
        功能测试                              :active, a1, after des3, 3d
        压力测试                               :after a1  , 20h
        测试报告                               : 48h
```
````
```mermaid
%% 语法示例
        gantt
        dateFormat  YYYY-MM-DD
        title 软件开发甘特图
        section 设计
        需求                      :done,    des1, 2014-01-06,2014-01-08
        原型                      :active,  des2, 2014-01-09, 3d
        UI设计                     :         des3, after des2, 5d
    未来任务                     :         des4, after des3, 5d
        section 开发
        学习准备理解需求                      :crit, done, 2014-01-06,24h
        设计框架                             :crit, done, after des2, 2d
        开发                                 :crit, active, 3d
        未来任务                              :crit, 5d
        耍                                   :2d
        section 测试
        功能测试                              :active, a1, after des3, 3d
        压力测试                               :after a1  , 20h
        测试报告                               : 48h
```