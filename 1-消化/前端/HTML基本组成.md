---
tags: [前端]
date: 2026-07-29
source: ""
status: 消化
---

```CSS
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

+ **作用**：这是一个一级标题，显示文字“**My First CSS Example**”，应用了前面定义的`h1`样式规则（白色、居中）。

#### `<p>This is a paragraph.</p>`

+ **作用**：这是一个段落，显示文字“**This is a paragraph.**”，应用了前面定义的`p`样式规则（Verdana字体，20像素大小）。

------

### 总结

这段代码会创建一个简单的网页，包含一个蓝色背景的页面，中间有一个白色居中的标题“**My First CSS Example**”，以及一个段落“**This is a paragraph.**”使用了Verdana字体和较大的文字大小。每一部分都由HTML结构定义内容，CSS负责装饰和布局。
