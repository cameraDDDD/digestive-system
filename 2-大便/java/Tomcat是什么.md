---
tags: [java]
date: 2026-07-29
source: ""
status: 大便
---

# Tomcat是什么

> Tomcat 是专为 Java Web 应用设计的轻量级服务器，负责接收浏览器请求、执行 Servlet/JSP 程序，并把结果返回给客户端

## 🔍 详细拆解：Tomcat 做了哪些事？

### ✅ 1. 启动一个 HTTP 服务（监听端口）

Tomcat 启动后，会在你设置的端口（默认是 8080）上监听 HTTP 请求：

```
http://localhost:8080/
```

这是最基本的功能，相当于内置了一个 Web 服务器。

------

### ✅ 2. 接收并解析浏览器发来的 HTTP 请求

+ Tomcat 解析请求头、请求方法（GET/POST）、URL、参数等；
+ 然后判断请求路径该交给哪个 Servlet 或 JSP 处理。

------

### ✅ 3. 调用你的 Java 程序（Servlet 或 JSP）

+ Tomcat 实现了 Servlet 规范，是一个标准的 **Servlet 容器**；
+ 会把请求包装成 `HttpServletRequest` 对象；
+ 把响应封装成 `HttpServletResponse` 对象；
+ 然后调用你写的 Servlet 的 `doGet()` 或 `doPost()` 方法。

------

### ✅ 4. 执行你的业务逻辑

比如你在 Servlet 中写了查询数据库、生成页面等逻辑，Tomcat 就会运行它。

------

### ✅ 5. 返回响应给浏览器

你在 Servlet 里调用 `response.getWriter().write(...)`，Tomcat 会把这个内容包装成 HTTP 响应，发回给用户。

------

## 📦 举个例子

你浏览器访问：

```
http://localhost:8080/myweb/hello
```

Tomcat 会做以下事：

1. 接收到这个 HTTP 请求；
2. 解析 `/myweb/hello`；
3. 找到你 web 应用中映射的 Servlet，比如 `HelloServlet`；
4. 调用 `HelloServlet.doGet()` 方法；
5. 你的代码执行，返回 “Hello World”；
6. Tomcat 把这个字符串包装成 HTTP 响应返回给浏览器。

------

## 🧠 总结一句话：

> Tomcat 是一个**会调用你 Java Web 程序的服务器**，它扮演了“接收请求 → 分发控制器 → 返回网页”的重要角色，是你写的 Java 网站的执行平台。