---
tags: [小工具]
date: 2026-07-29
source: ""
status: 大便
---

# **`pandoc`**命令

`Pandoc` 是一个开源的文档转换工具，<a href="#form">支持文档格式的双向或单向转换</a>。你可以从 `Pandoc`的 [官方网站](https://pandoc.org/)下载适合你操作系统的安装包，然后按照安装向导进行安装。此外，官方还提供了一个[在线运行网站](https://pandoc.org/try/)。阅读[pandoc用户指南](https://pandoc.org/MANUAL.html)查看更多技巧。



## 入门

打开一个命令行，输入`pandoc`，您应该会看到光标就在那里， 等待你输入一些东西。键入以下内容：

```markdown
Hello *pandoc*!

- one
- two
```

*不知道为什么，第二行必须是空行*

然后按下<kbd>ctrl</kbd>+<kbd>z</kbd>,回车，你现在应该会看到您的文本转换为 HTML！

```html
<p>Hello <em>pandoc</em>!</p>
<ul>
<li>one</li>
<li>two</li>
</ul>
```

调用 `pandoc `时，未指定任何输入文件，它都作为 “过滤器” 运行，从 终端并将其输出发送回终端。您可以使用 此功能用于玩弄 `pandoc`。默认情况下，input 被解释为 markdown，而 output 是 HTML。

<img src="..\图片\pandoc过滤器.png" style="zoom:50%;" />

让我们尝试*从* HTML *转换为* markdown：

```
pandoc -f html -t markdown
```

现在键入：

```
<p>Hello <em>pandoc</em>!</p>
```

回车，<kbd>ctrl</kbd>+<kbd>z</kbd>,回车

您应该会看到：

```
Hello *pandoc*!
```

### 基本命令

`pandoc -s file -o file`

其中-s表示stand（生成独立的文件，没有则会生成文档片段），-o表示output。`Pandoc` 通常可以从文件扩展名中找出输入和输出格式。所以，你可以直接使用命令如：

```
pandoc file.md -o file.html
```

### 指定格式

```
pandoc -f markdown -t latex hello.txt
```

在上面的指令中-f表示指定输入格式（from），-t表示指定输出格式（to），结果将输出到屏幕。如果不想输出到屏幕，加上`-o 文件名`即可。

### 从web中读取

可以给出绝对URI而不是输入文件。在这种情况下，`pandoc`将使用HTTP获取内容：

```
pandoc -s https://pandoc.org/getting-started.html -t markdown -o file.md
```

其中`-t markdown`可以省略。

转换成word

```
pandoc -s https://pandoc.org/getting-started.html -t docx -o file.docx
```

读取我学校的官网页面
```
pandoc -s https://www.jxufe.edu.cn -o jufe.html
```

### 转pdf

`pandoc`无法直接生成pdf文件，需要安装一个`LateX`引擎，如[`MiKTeX`](https://miktex.org/download),这样，当输入命令

`pandoc file.md -o file.pdf`时，`pandoc`就会把markdown文件先转换成`LeTex`文件，再调用`Latex`引擎将`LaTeX`文件转换成`pdf`文件。安装过程也很简单，先找到[`MiKTeX`](https://miktex.org/download)官网，安装后根据提示安装缺少的宏文件即可。

### 命令[例子](https://pandoc.org/demos.html)(生肉)

1. HTML 片段：

   ```
   pandoc MANUAL.txt -o example1.html
   ```

2. 独立 HTML 文件：

   ```
   pandoc -s MANUAL.txt -o example2.html
   ```

3. 包含目录、CSS 和自定义页脚的 HTML：

   ```
   pandoc -s --toc -c pandoc.css -A footer.html MANUAL.txt -o example3.html
   ```

4. 乳胶：

   ```
   pandoc -s MANUAL.txt -o example4.tex
   ```

5. 从 LaTeX 到 markdown：

   ```
   pandoc -s example4.tex -o example5.text
   ```

6. reStructuredText 的

   ```
   pandoc -s -t rst --toc MANUAL.txt -o example6.text
   ```

7. 富文本格式 （RTF）：

   ```
   pandoc -s MANUAL.txt -o example7.rtf
   ```

8. Beamer 幻灯片：

   ```
   pandoc -t beamer SLIDES -o example8.pdf
   ```

9. DocBook XML：

   ```
   pandoc -s -t docbook MANUAL.txt -o example9.db
   ```

10. 手册页：

    ```
    pandoc -s -t man pandoc.1.md -o example10.1
    ```

11. 上下文：

    ```
    pandoc -s -t context MANUAL.txt -o example11.tex
    ```

12. 将网页转换为 Markdown：

    ```
    pandoc -s -r html http://www.gnu.org/software/make/ -o example12.text
    ```

13. 从 markdown 到 PDF：

    ```
    pandoc MANUAL.txt --pdf-engine=xelatex -o example13.pdf
    ```

14. 带有编号部分和自定义 LaTeX 标题的 PDF：

    ```
    pandoc -N --variable "geometry=margin=1.2in" --variable mainfont="Palatino" --variable sansfont="Helvetica" --variable monofont="Menlo" --variable fontsize=12pt --variable version=2.0 MANUAL.txt --include-in-header fancyheaders.tex --pdf-engine=lualatex --toc -o example14.pdf
    ```

15. ipynb （Jupyter 笔记本）：

    ```
    pandoc example15.md -o example15.ipynb
    ```

16. HTML 幻灯片显示：

    ```
    pandoc -s --mathml -i -t dzslides SLIDES -o example16a.html
    ```

    ```
    pandoc -s --webtex -i -t slidy SLIDES -o example16b.html
    ```

    ```
    pandoc -s --mathjax -i -t revealjs SLIDES -o example16d.html
    ```

17. HTML 中的 TeX 数学：

    ```
    pandoc math.text -s -o mathDefault.html
    ```

    ```
    pandoc math.text -s --mathml  -o mathMathML.html
    ```

    ```
    pandoc math.text -s --webtex  -o mathWebTeX.html
    ```

    ```
    pandoc math.text -s --mathjax -o mathMathJax.html
    ```

    ```
    pandoc math.text -s --katex   -o mathKaTeX.html
    ```

18. 分隔代码块的语法高亮显示：

    ```
    pandoc code.text -s --highlight-style pygments -o example18a.html
    ```

    ```
    pandoc code.text -s --highlight-style kate -o example18b.html
    ```

    ```
    pandoc code.text -s --highlight-style monochrome -o example18c.html
    ```

    ```
    pandoc code.text -s --highlight-style espresso -o example18d.html
    ```

    ```
    pandoc code.text -s --highlight-style haddock -o example18e.html
    ```

    ```
    pandoc code.text -s --highlight-style tango -o example18f.html
    ```

    ```
    pandoc code.text -s --highlight-style zenburn -o example18g.html
    ```

19. GNU Texinfo：

    ```
    pandoc MANUAL.txt -s -o example19.texi
    ```

20. OpenDocument XML 文件：

    ```
    pandoc MANUAL.txt -s -t opendocument -o example20.xml
    ```

21. ODT（OpenDocument 文本，可由 OpenOffice 读取）：

    ```
    pandoc MANUAL.txt -o example21.odt
    ```

22. MediaWiki 标记：

    ```
    pandoc -s -t mediawiki --toc MANUAL.txt -o example22.wiki
    ```

23. EPUB 电子书：

    ```
    pandoc MANUAL.txt -o MANUAL.epub
    ```

24. Markdown 引用：

    ```
    pandoc -s --bibliography biblio.bib --citeproc CITATIONS -o example24a.html
    ```

    ```
    pandoc -s --bibliography biblio.json --citeproc --csl chicago-fullnote-bibliography.csl CITATIONS -o example24b.html
    ```

    ```
    pandoc -s --bibliography biblio.yaml --citeproc --csl ieee.csl CITATIONS -t man -o example24c.1
    ```

25. 纺织作家：

    ```
    pandoc -s MANUAL.txt -t textile -o example25.textile
    ```

26. 纺织品阅读器：

    ```
    pandoc -s example25.textile -f textile -t html -o example26.html
    ```

27. 组织模式：

    ```
    pandoc -s MANUAL.txt -o example27.org
    ```

28. AsciiDoc 文档：

    ```
    pandoc -s MANUAL.txt -t asciidoc -o example28.txt
    ```

29. Word 文档：

    ```
    pandoc -s MANUAL.txt -o example29.docx
    ```

30. LaTeX 数学到 docx：

    ```
    pandoc -s math.tex -o example30.docx
    ```

31. DocBook 转 markdown：

    ```
    pandoc -f docbook -t markdown -s howto.xml -o example31.text
    ```

32. MediaWiki 到 html5：

    ```
    pandoc -f mediawiki -t html5 -s haskell.wiki -o example32.html
    ```

33. 分块 HTML：

    ```
    pandoc -t chunkedhtml --split-level=2 --toc --toc-depth=2 --number-sections -o example33 MANUAL.txt
    ```

34. 引用 docx 的 Docx：

    ```
    pandoc --reference-doc twocolumns.docx -o UsersGuide.docx MANUAL.txt
    ```

35. Docx 到 markdown，包括数学：

    ```
    pandoc -s example30.docx -t markdown -o example35.md
    ```

36. EPUB 转换为纯文本：

    ```
    pandoc MANUAL.epub -t plain -o example36.text
    ```

37. 使用模板从结构化生成表 数据：

    ```
    pandoc fishwatch.yaml -t rst --template fishtable.rst -o fish.rst # see also the partial species.rst
    ```

38. 将书目从 BibTeX 转换为 CSL JSON：

    ```
    pandoc biblio.bib -t csljson -o biblio2.json
    ```

39. 制作书目的格式版本：

    ```
    pandoc biblio.bib --citeproc --csl ieee.csl -s -o biblio.html
    ```











<a id="form">![](https://pandoc.org/diagram.svgz?v=20241207212721)</a>
