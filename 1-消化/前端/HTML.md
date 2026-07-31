---
tags: [前端]
date: 2026-07-29
source: ""
status: 消化
---

# HTML

> [参考](https://developer.mozilla.org/zh-CN/docs/Learn_web_development/Core/Structuring_content/Basic_HTML_syntax#%E5%9D%97%E7%BA%A7%E5%85%83%E7%B4%A0%E5%92%8C%E5%86%85%E8%81%94%E5%85%83%E7%B4%A0)

[toc]

## HTML文档基础

所有的HTML5文档都要以`<!DOCTYPE html>`声明，

HTML 文档本身以`<html>` 开头，以 `</html>`结尾，

HTML 文档的可见部分位于 `<body>`和`</body>` 之间。

### 例

```html
<!DOCTYPE html>
<html>
<body>

<h1>My First Heading</h1>
<p>My first paragraph.</p>

</body>
</html>
```

### `<!DOCTYPE>` 声明

该声明表示文档类型，并帮助浏览器正确显示 Web 页面。`<!DOCTYPE>`

它只能出现在页面顶部（在任何 HTML 标签之前）一次。

该声明不区分大小写。`<!doctype>`

HTML5 的声明是：`<!DOCTYPE html>`

### HTML 标题

HTML 标题使用`<h1>`到`<h6>`标记定义。

`<h1>`定义最重要的标题。 `<h6>`定义最不重要的标题：

#### 例

```html
<h1>This is heading 1</h1>
<h2>This is heading 2</h2>
<h3>This is heading 3</h3>
```

### HTML 链接

HTML 链接使用`<a>`标签定义

#### 例

```html
<a href="https://www.w3schools.com">This is a link</a>
```

### HTML 图像

HTML 图像是使用 `<img>`tag 定义的。

| src    | 路径                                  |
| ------ | ------------------------------------- |
| alt    | 替换文本：尝试显示不存在的图像，则将会显示 alt 属性的值。 |
| width  | 宽                                    |
| height | 高                                    |

#### 例

```html
<img src="w3schools.jpg" alt="W3Schools.com" width="10" height="10">
```

### HTML 不区分大小写

HTML 标记不区分大小写`<P>`跟`<p>`效果是一样的

**虽然HTML 标准不需要小写标记，但 W3C 建议在 HTML 中使用小写，并且对于更严格的文档类型（如 XHTML）要求小写**

---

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

> **备注：** HTML5 重新定义了元素的类别：见[元素内容分类](https://html.spec.whatwg.org/multipage/indices.html#element-content-categories)。尽管这些新的定义更精确，但却比上述的"块级元素"和"内联元素"更难理解，因此在之后的讨论中仍使用旧的定义

块级元素和内联元素由css的display属性值决定，块级元素是block，内联元素是inline。

---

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

没有内容的 HTML 元素称为空元素，`<br>`标签定义一个换行符，是没有结束标签的空元素

---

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

---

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

元数据就是描述数据的数据,而HTML有一个"官方的"方式来为一个文档添加元数据--meta标签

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

---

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

描述列表使用与其他列表类型不同的包裹标签--`<dl>`(**description term**)元素包裹;此外,每一项都用`<dt>`(**description term**)元素包裹.每个描述都用`<dd>`(**description definition**)元素包裹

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

---

## 常见标签

### em

<em>斜体</em>

#### 示例

```html
<em>斜体</em>
```

如果仅仅为了获得斜体样式而不增加语义辅助,可以使用`<span>`元素和一些 CSS，或者是`<i>`元素

### strong

<strong>加粗</strong>

```html
<strong>加粗</strong>
```

<b>b标签也可以加粗,但是没有语义</b>

### span和div

<p>span元素和div元素都没有语义,span标签通常用于对<span style="color: red;">一小段文字</span>进行包裹,主要用于局部样式控制或 JavaScript 操作</p>

```html
<p>span元素和div元素都没有语义,span标签通常用于对<span style="color: red;">一小段文字</span>进行包裹</p>
```

span是行内元素,div是块级元素

### mark

<mark>高亮</mark>

```html
<mark>高亮</mark>
```

### u

<u>下划线</u>

```html
<u>下划线</u>
```

### a

<a>链接</a>

如果把一个img元素放在a标记之间,这个图像就会像文本一样可单击

### q

<q>引用</q>

被q标签包裹的文本表示被引用,浏览器会以双引号包裹它们

### blockquote

<blockquote>长引用
</blockquote>

在浏览器中表现为整块缩进

### br

换行

---

## 文档与网站架构

为了实现语义化标记,可使用元素来无歧义地表示网站结构的各个内容区段

+ `<header>`:页眉
+ `<nav>`:导航栏
+ `<main>`:主内容,主内容还可以有各种子内容区段
+ `<aside>`:侧边栏,经常嵌套在`main`中
+ `<footer>`:页脚

---

## 字符实体

在HTML中,有时想要打出<>这两个字符,这时就可以使用字符实体(character entity)

### 示例

```html
<p> The &lt;html&gt; element rocks.</p>
```

<p> The &lt;html&gt; element rocks.</p>

&则是`&amp;`

更详尽的字符实体清单,访问<www.unicode.org/charts>

有时可以使用编号的表达方式

```html
&#100;
```

&#100;

---

## Web表单

web 表单是由一个或多个**表单控件**（有时称为**小部件**），以及一些有助于构建整个表单的附加元素组成--通常被称为 **HTML 表单**。这些控件可以是文本字段（单行或多行）、选择框、按钮、复选框或单选按钮，大部分是使用input元素创建的，尽管还有一些其他元素需要学习。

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

---

## 完整示例

下面是一段结合 HTML 与 CSS 的完整示例：

```html
<!DOCTYPE html>
<html>
<head>
<style>
body {
  background-color: lightblue;
}

h1 {
  color: white;
  text-align: center;
}

p {
  font-family: verdana;
  font-size: 20px;
}
</style>
</head>
<body>

<h1>My First CSS Example</h1>
<p>This is a paragraph.</p>

</body>
</html>
```

下面是对这段代码逐行的详细讲解：

------

### **HTML部分**

#### `<!DOCTYPE html>`

+ **作用**：告诉浏览器使用哪种HTML版本来解析文档。
   这是一种声明，指定当前文档是HTML5。

#### `<html>`

+ **作用**：定义HTML文档的根元素，所有内容都放在这个标签内。

#### `<head>`

+ **作用**：包含文档的元信息（meta information），比如标题、样式表、脚本等，这部分内容不会直接显示在网页中。

#### `<style>`

+ **作用**：嵌入CSS样式，用于定义HTML元素的外观。

------

### **CSS部分**

CSS是用来控制网页样式的，这里通过`<style>`标签定义了页面的样式规则：

#### `body { background-color: lightblue; }`

+ **选择器**：`body`，选中整个网页的背景。
+ **规则**：设置网页背景颜色为浅蓝色（`lightblue`）。

#### `h1 { color: white; text-align: center; }`

+ **选择器**：`h1`，选中所有的一级标题。

+ **规则**：
+ `color: white;` 将标题文字设置为白色。
+ `text-align: center;` 将标题内容居中对齐。

#### `p { font-family: verdana; font-size: 20px; }`

+ **选择器**：`p`，选中所有段落。

+ **规则**：
+ `font-family: verdana;` 设置段落字体为Verdana。
+ `font-size: 20px;` 将段落文字的大小设置为20像素。

------

### **HTML内容部分**

#### `<body>`

+ **作用**：定义网页的主体内容，所有可见内容都放在这个标签内。

#### `<h1>My First CSS Example</h1>`

+ **作用**：这是一个一级标题，显示文字"**My First CSS Example**"，应用了前面定义的`h1`样式规则（白色、居中）。

#### `<p>This is a paragraph.</p>`

+ **作用**：这是一个段落，显示文字"**This is a paragraph.**"，应用了前面定义的`p`样式规则（Verdana字体，20像素大小）。

------

### 总结

这段代码会创建一个简单的网页，包含一个蓝色背景的页面，中间有一个白色居中的标题"**My First CSS Example**"，以及一个段落"**This is a paragraph.**"使用了Verdana字体和较大的文字大小。每一部分都由HTML结构定义内容，CSS负责装饰和布局。
