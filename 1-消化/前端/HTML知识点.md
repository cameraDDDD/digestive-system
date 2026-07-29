---
tags: [前端]
date: 2026-07-29
source: ""
status: 消化
---

# HTML知识点

> [参考](https://developer.mozilla.org/zh-CN/docs/Learn_web_development/Core/Structuring_content/Basic_HTML_syntax#%E5%9D%97%E7%BA%A7%E5%85%83%E7%B4%A0%E5%92%8C%E5%86%85%E8%81%94%E5%85%83%E7%B4%A0)

[toc]

## 块级元素和内联元素

在 HTML 中有两种你需要知道的重要元素类别，块级元素和内联元素。

+ 块级元素在页面中以块的形式展现。一个块级元素出现在它前面的内容之后的新行上。任何跟在块级元素后面的内容也会出现在新的行上。块级元素通常是页面上的结构元素。例如，一个块级元素可能代表标题、段落、列表、导航菜单或页脚。一个块级元素不会嵌套在一个内联元素里面，但它可能嵌套在另一个块级元素里面。
+ 内联元素通常出现在块级元素中并环绕文档内容的一小部分，而不是一整个段落或者一组内容。内联元素不会导致文本换行。它通常与文本一起使用，例如，`<a>`元素创造一个超链接`<em>`和`<strong>`等元素创建强调。

例如

```html
<em>第一</em><em>第二</em><em>第三</em>

<p>第四</p>
<p>第五</p>
<p>第六</p>
```

---

<em>第一</em><em>第二</em><em>第三</em>

<p>第四</p>
<p>第五</p>
<p>第六</p>

---

`<em>`是一个内联元素，而`</p>`是一个块级元素.

> **备注：** HTML5 重新定义了元素的类别：见[元素内容分类](https://html.spec.whatwg.org/multipage/indices.html#element-content-categories)。尽管这些新的定义更精确，但却比上述的“块级元素”和“内联元素”更难理解，因此在之后的讨论中仍使用旧的定义

块级元素和内联元素由css的display属性值决定，块级元素是block，内联元素是inline。



## 空元素

不是所有元素都拥有开始标签、内容和结束标签。一些元素只有一个标签，通常用来在此元素所在位置插入/嵌入一些东西。这些元素被称为[空元素](https://developer.mozilla.org/zh-CN/docs/Glossary/Void_element)。例如：元素`<img>`是用来在页面插入一张指定的图片。

```HTML
<img
  src="https://roy-tian.github.io/learning-area/extras/getting-started-web/beginner-html-site/images/firefox-icon.png"
  alt="Firefox 图标" />
```

<img
  src="https://roy-tian.github.io/learning-area/extras/getting-started-web/beginner-html-site/images/firefox-icon.png"
  alt="Firefox 图标" />

在HTML规范里,空元素的标签末尾不需要加/,但当你希望你的 HTML 是有效的 XML 时，这么做也没问题。因为XML要求空元素末尾要加/,**建议不要加/**

## 属性

元素也可以拥有属性,属性在标签内

属性必须包含：

+ 一个空格，它在属性和元素名称之间。如果一个元素具有多个属性，则每个属性之间必须由**空格**分隔
+ 属性名称，后面跟着一个等于号
+ 一个属性值，由一对引号（""）引起来

如

```html
<p class="editor-note">
    My cat is very grumpy
</p>
```



## 头部

HTML 头部包含 HTML`<head>`元素的内容，与`<body>`元素内容不同，页面在浏览器加载后它的内容不会在浏览器中显示，它的作用是保存页面的一些元数据

例如:

```html
<!doctype html>
<html lang="zh-CN">
  <head>
    <meta charset="utf-8" />
    <title>我的测试页面</title>
  </head>
  <body>
    <p>这是我的页面</p>
  </body>
</html>
```

<!doctype html>
<html lang="zh-CN">
  <head>
    <meta charset="utf-8" />
    <title>我的测试页面</title>
  </head>
  <body>
    <p>这是我的页面</p>
  </body>
</html>

### title元素

title元素的内容是一项元数据，用于表示整个 HTML 文档的标题,如

```html
<title>我的测试页面</title>
```

<img src="C:\Users\kevin\Desktop\笔记\文档补充\图片\image-20250702221034110.png" alt="image-20250702221034110" style="zoom:50%;" />

### meta元素

元数据就是描述数据的数据,而HTML有一个“官方的”方式来为一个文档添加元数据——meta标签

如:

```html
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
```

meta元素是空元素(没有结束标签)

一个meta元素通常会包含两个属性,**name**和**content**

+ `name` 指定了 meta 元素的类型；说明该元素包含了什么类型的信息
+ `content` 指定了实际的元数据内容

如:

```html
<meta name="author" content="Chris Mills" />
<meta
  name="description"
  content="The MDN Web Docs Learning Area aims to provide
complete beginners to the Web with all they need to know to get
started with developing web sites and applications." />
```

description类型的meta通常被用在搜索引擎中描述网页

<img src="https://developer.mozilla.org/zh-CN/docs/Learn_web_development/Core/Structuring_content/Webpage_metadata/mdn-search-result.png" style="zoom: 33%;" >

### 网页图标

#### 示例

```html
<link rel="icon" href="favicon.ico" type="image/x-icon" />
```

将favicon.ico放在html根目录下,即可显示网站图标![image-20250703103213404](C:\Users\kevin\Desktop\笔记\文档补充\图片\image-20250703103213404.png)

大多数浏览器也支持更通用的格式,如 `.gif` 或 `.png`

还可以在不同场景使用不同的图标

```html
<link rel="icon" href="/favicon-48x48.[some hex hash].png" />
<link rel="apple-touch-icon" href="/apple-touch-icon.[some hex hash].png" />
```

文件名嵌入哈希值方便浏览器进行缓存优化



### 应用CSS

#### 示例

```html
<link rel="stylesheet" href="my-css-file.css" />
```

`rel="stylesheet"`表明这是文档的样式表,而`href`包含了样式表文件的路径

### 应用JavaScript

#### 示例

```html
<script src="my-js-file.js" defer></script>
```

**script元素**也放在文件的头部,包含`src`属性指向JS文件路径

**defer**表示在解析完成 HTML 后再加载 JavaScript,这样就可以确保不会因为 JavaScript 试图访问页面上不存在的 HTML 元素而产生错误



## 列表

html中有三种类型的列表：无序列表、有序列表和描述列表

### 无序列表(ordered list)

每份无序列表从`<ul>`元素开始,然后用`<li>`**(list item)**元素把每个列出的项包裹起来

#### 示例

```html
<ul>
  <li>豆浆</li>
  <li>油条</li>
  <li>豆汁</li>
  <li>焦圈</li>
</ul>
```

<ul>
  <li>豆浆</li>
  <li>油条</li>
  <li>豆汁</li>
  <li>焦圈</li>
</ul>

### 有序列表(unordered list)

有序列表的结构与无序列表一样,除了用`<ol>`元素而不是`<ul>`元素包裹列表

#### 示例

```html
<ol>
  <li>打开冰箱门</li>
  <li>把大象装进去</li>
  <li>关闭冰箱门</li>
</ol>
```

<ol>
  <li>打开冰箱门</li>
  <li>把大象装进去</li>
  <li>关闭冰箱门</li>
</ol>
注意,ol元素和ul元素只能包含li元素

### 描述列表

描述列表的目的是标记一组项目及其相关描述,如术语和定义或问题和答案

描述列表使用与其他列表类型不同的包裹标签——`<dl>`(**description term**)元素包裹;此外,每一项都用`<dt>`(**description term**)元素包裹.每个描述都用`<dd>`(**description definition**)元素包裹

#### 示例

```html
<dl>
  <dt>内心独白</dt>
  <dd>
    戏剧中，某个角色对自己的内心活动或感受进行念白表演，这些台词只面向观众，而其他角色不会听到。
  </dd>
  <dt>语言独白</dt>
  <dd>
    戏剧中，某个角色把自己的想法直接进行念白表演，观众和其他角色都可以听到。
  </dd>
  <dt>旁白</dt>
  <dd>
    戏剧中，为渲染幽默或戏剧性效果而进行的场景之外的补充注释念白，只面向观众，内容一般都是角色的感受、想法、以及一些背景信息等。
  </dd>
  <dd>
    注意:一个术语可以同时有多个描述
  </dd>
</dl>
```

<dl>
  <dt>内心独白</dt>
  <dd>
    戏剧中，某个角色对自己的内心活动或感受进行念白表演，这些台词只面向观众，而其他角色不会听到。
  </dd>
  <dt>语言独白</dt>
  <dd>
    戏剧中，某个角色把自己的想法直接进行念白表演，观众和其他角色都可以听到。
  </dd>
  <dt>旁白</dt>
  <dd>
    戏剧中，为渲染幽默或戏剧性效果而进行的场景之外的补充注释念白，只面向观众，内容一般都是角色的感受、想法、以及一些背景信息等。
  </dd>
  <dd>
    注意:一个术语可以同时有多个描述
  </dd>
</dl>


## 文档与网站架构

为了实现语义化标记,可使用元素来无歧义地表示网站结构的各个内容区段

+ `<header>`:页眉
+ `<nav>`:导航栏
+ `<main>`:主内容,主内容还可以有各种子内容区段
+ `<aside>`:侧边栏,经常嵌套在`main`中
+ `<footer>`:页脚

## 字符实体

在HTML中,有时想要打出<>这两个字符,这时就可以使用字符实体(character entity)

### 示例

```html
<p> The &lt;html&gt; element rocks.</p>
```

<p> The &lt;html&gt; element rocks.</p>

&则是`&amp;`

更详尽的字符实体清单,访问<www.unicode.org/charts>

有时可以使用编号的表达方式

```html
&#100;
```

&#100;

## Web表单

web 表单是由一个或多个**表单控件**（有时称为**小部件**），以及一些有助于构建整个表单的附加元素组成——通常被称为 **HTML 表单**。这些控件可以是文本字段（单行或多行）、选择框、按钮、复选框或单选按钮，大部分是使用input元素创建的，尽管还有一些其他元素需要学习。

### form元素

**例**

```html
<form action="/upload" method="post"></form>
```

+ `action` 属性定义了在提交表单时，应该把所收集的数据送给谁（URL）去处理。
+ `method` 属性定义了发送数据的 HTTP 方法（通常是 `get` 或 `post`）。

### label元素

可选

**例**

```html
<label for="name">Name:</label>
<input type="text" id="name" name="user_name" />
```

label元素通过 `for` 属性与对应的表单控件关联起来,点击Name:即可聚焦输入框,**增加点击区域**,语义化结构

### input元素

`<input>` 元素是最常用的表单元素之一，它可以创建文本输入框、密码框、单选按钮、复选框等。`type` 属性定义了输入框的类型，`id` 属性用于关联 `<label>` 元素，**`name` 属性用于标识表单字段**。

**例**

```html
<label for="name">Name:</label>
<input type="text" id="name" name="user_name" />
```

### select元素

`<select>` 元素用于创建下拉列表，而 `<option>` 元素用于定义下拉列表中的选项

**例**

```html
<label for="country">国家:</label>
    <select id="country" name="country">
    <option value="cn">CN</option>
    <option value="usa">USA</option>
    <option value="uk">UK</option>
</select>
```

### button元素

button元素用于完成最后的表单提交

```html
<li class="button">
  <button type="submit">Send your message</button>
</li>
```

你会看到button元素也接受一个 `type`属性，它接受 `submit`、`reset` 或者 `button` 三个值中的任一个。

+ 单击 `type` 属性定义为 `submit` 值（也是默认值）的按钮会发送表单的数据到form元素的 `action` 属性所定义的网页。
+ 单击 `type` 属性定义为 `reset` 值的按钮 将所有表单小部件重新设置为它们的默认值。从用户体验的角度来看，这被认为是一种糟糕的做法。
+ 单击 `type` 属性定义为 `button` 值的按钮，不会发生任何事！这听起来很傻，但是用 JavaScript 构建定制按钮非常有用。
