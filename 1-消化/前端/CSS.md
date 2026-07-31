---
tags: [前端]
date: 2026-07-29
source: ""
status: 消化
---

# CSS

[toc]

## 样式引入方法

### 优先级

> **（内联样式）Inline style > （内部样式）Internal style sheet  =（外部样式）External style sheet > 浏览器默认样式**

### 内联样式

元素中嵌入的样式,如：

```html
<p style="color:blue;margin-left:20px;">
```

### 内部样式

写在head头里的css,如

```html
<style type="text/css">
	h3{color:green;}
</style>
```

### 外部样式

也是在head里，通过link标签引入的样式

```html
<head>
	<link rel="stylesheet" type="text/css" href="mystyle.css">
</head>
```

---

## 属性

### 文本装饰

#### 下划线

```css
text-decoration: underline;
```

#### 删除线

```css
text-decoration: line-through;
```

如果文本继承了不想要的文本装饰,可以用none来去除装饰

```css
text-decoration: none;
```

### 不透明度（opacity）

CSS 的 `opacity` 属性用于设置元素的不透明度（透明度）。它的 **有效范围是从 `0` 到 `1`**，具体解释如下：

+ **`0`**：完全透明，元素不可见。

+ **`1`**：完全不透明（默认值），元素完全可见。

+ 介于 `0` 和 `1` 的值

  ：半透明。例如：

  + `0.5`：50% 不透明，50% 透明。
  + `0.8`：80% 不透明，20% 透明。

#### 示例代码

```html
<!DOCTYPE html>
<html>
<head>
  <style>
    .opaque {
      background-color: red;
      opacity: 1; /* 完全不透明 */
    }
    .semi-transparent {
      background-color: green;
      opacity: 0.5; /* 半透明 */
    }
    .transparent {
      background-color: blue;
      opacity: 0; /* 完全透明 */
    }
  </style>
</head>
<body>
  <div class="opaque">不透明</div>
  <div class="semi-transparent">半透明</div>
  <div class="transparent">完全透明</div>
</body>
</html>
```

#### 注意事项

1. **继承性**：`opacity` 会影响元素的所有子元素，包括文本和其他子节点，这可能会导致不需要的透明效果。
2. **不影响布局**：`opacity` 改变了元素的视觉透明度，但不会影响元素的尺寸、位置或在页面中的布局。

如果只想让背景透明，而不影响子元素，可以结合 `rgba()` 或 `hsla()` 设置背景色的透明度：

```css
background-color: rgba(255, 0, 0, 0.5); /* 红色，50%透明 */
```
