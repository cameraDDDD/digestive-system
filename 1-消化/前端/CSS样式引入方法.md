---
tags: [前端]
date: 2026-07-29
source: ""
status: 消化
---



## 优先级

> **（内联样式）Inline style > （内部样式）Internal style sheet  =（外部样式）External style sheet > 浏览器默认样式**

## 内联样式

元素中嵌入的样式,如：

```html
<p style="color:blue;margin-left:20px;">
```

## 内部样式

写在head头里的css,如

```html
<style type="text/css">
	h3{color:green;}
</style>
```

## 外部样式

也是在head里，通过link标签引入的样式

```html
<head>
	<link rel="stylesheet" type="text/css" href="mystyle.css">
</head>
```

