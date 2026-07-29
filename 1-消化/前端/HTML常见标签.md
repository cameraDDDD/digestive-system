---
tags: [前端]
date: 2026-07-29
source: ""
status: 消化
---

# HDML常见标签

[toc]

## em

<em>斜体</em>

### 示例

```html
<em>斜体</em>
```

如果仅仅为了获得斜体样式而不增加语义辅助,可以使用`<span>`元素和一些 CSS，或者是`<i>`元素



## strong

<strong>加粗</strong>

```html
<strong>加粗</strong>
```

<b>b标签也可以加粗,但是没有语义</b>



## span和div

<p>span元素和div元素都没有语义,span标签通常用于对<span style="color: red;">一小段文字</span>进行包裹,主要用于局部样式控制或 JavaScript 操作</p>

```html
<p>span元素和div元素都没有语义,span标签通常用于对<span style="color: red;">一小段文字</span>进行包裹</p>
```

span是行内元素,div是块级元素





## mark

<mark>高亮</mark>

```html
<mark>高亮</mark>
```



## u

<u>下划线</u>

```html
<u>下划线</u>
```



## a

<a>链接</a>

如果把一个img元素放在a标记之间,这个图像就会像文本一样可单击



## q

<q>引用</q>

被q标签包裹的文本表示被引用,浏览器会以双引号包裹它们



## blockquote

<blockquote>长引用
</blockquote>

在浏览器中表现为整块缩进



## br

换行



