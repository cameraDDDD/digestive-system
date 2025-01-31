# HTML5文档基本示例

## 基本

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

## <！DOCTYPE> 声明

该声明表示文档类型，并帮助浏览器正确显示 Web 页面。`<!DOCTYPE>`

它只能出现在页面顶部（在任何 HTML 标签之前）一次。

该声明不区分大小写。`<!doctype>`

HTML5 的声明是：`<!DOCTYPE>`

## HTML 标题

HTML 标题使用<h1>到<h6>标记定义。

```
<h1>定义最重要的标题。 <h6>定义最不重要的标题：
```

### 例
```html
<h1>This is heading 1</h1>
<h2>This is heading 2</h2>
<h3>This is heading 3</h3>
```

## HTML 链接

HTML 链接使用`<a>`标签定义

### 例

```html
<a href="https://www.w3schools.com">This is a link</a>
```

HTML images are defined with the `<img>` tag.

The source file (`src`), alternative text (`alt`),  `width`, and `height` are provided as attributes:

## HTML 图像

HTML 图像是使用 `<img>`tag 定义的。

`src(路径)alt(替换文本：如果我们尝试显示不存在的图像，则将显示 alt 属性的值。)width(宽)height(高)`作为属性提供：

### 例

```html
<img src="w3schools.jpg" alt="W3Schools.com" width="10
```

## 空 HTML 元素

没有内容的 HTML 元素称为空元素。

该标签定义一个换行符，而 是没有结束标签的空元素：`<br>`

## HTML 不区分大小写

HTML 标记不区分大小写：表示与 .`<P>``<p>`

HTML 标准不需要小写标记，但 W3C **建议**在 HTML 中使用小写，并且对于更严格的文档类型（如 XHTML）**要求**小写。