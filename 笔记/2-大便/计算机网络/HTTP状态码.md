---
tags: [计算机网络]
date: 2026-07-29
source: ""
status: 大便
---

# HTTP状态码

> 状态码如200 OK,以三位数字和原因短语组成


| 状态码 | 类别          | 原因短语                     |
| ------ | ------------- | ---------------------------- |
| 1XX    | Informational | 接收的请求正在处理           |
| 2XX    | Success       | 请求正常处理完毕             |
| 3XX    | Redirection   | 需要进行附加的操作以完成请求 |
| 4XX    | Client Error  | 服务器无法处理请求           |
| 5XX    | Server Error  | 服务器处理请求出错           |

只要遵守状态码类别的定义,即使改变RFC2616中定义的状态码,或服务端自行创建状态码都没问题

仅记录在[RFC2616](https://www.rfc-editor.org/rfc/rfc2616.html)上的状态码就达40种,再加上RFC4918,RFC5842,RFC6585等扩展,数量就达60余种

下面是具有代表性的14个状态码

## 2XX 成功

2XX的相应结果表明请求被成功处理了

### 200 OK

表示请求被正常处理



### 204 NO Content

表示成功处理请求,且没有返回信息,浏览器或客户端不需要刷新页面内容,通常继续当前页面或视图



### 206 Partial Content

表示服务器成功处理了部分 GET 请求（非全部内容），是客户端通过 `Range` 头部字段请求的特定内容范围的结果



## 3XX 重定向

3XX的响应结果表明浏览器要执行某些特殊的处理以正确处理请求

### 301 Moved Permanently

请求的资源已经被永久移动到了新的 URL 地址，所有后续请求应该使用这个新的地址

通常会返回新的地址在 `Location` 响应头中

**例如**

```http
GET /old-page.html HTTP/1.1
Host: example.com
```

返回

```http
HTTP/1.1 301 Moved Permanently
Location: https://example.com/new-page.html
```

随后,浏览器就会自动跳转到新的地址



### 302 Found

表示请求的资源临时被移到其他位置，客户端应使用响应头中的 `Location` 指定的新 URL 来访问资源,浏览器通常不会缓存

**例如**

```http
GET /dashboard HTTP/1.1
```

返回

```http
HTTP/1.1 302 Found
Location: /login
```

随后,浏览器自动跳转到登录页面



### 303 See Other

与302作用相同,但303明确表示客户端应使用GET方法获取资源



### 304 Not Modified

表示服务器端允许访问资源,但未满足条件



### 307 Temporary Redirect

与302 Found 有着相同的含义,不会从POST变成GET



## 4XX客户端错误

4XX的响应结果表明客户端是发生错误的原因所在

### 400 Bad Request

该状态码表示请求报文中存在语法错误



### 401 Unauthorized

请求未通过身份验证，服务器拒绝提供资源。客户端必须提供有效的身份验证凭据（如用户名和密码）才能访问



### 403 Forbidden

请求被拒绝,可能会在返回实体的主体部分对原因进行描述



### 404 Not Found

表示服务器上无法找到请求的资源



## 5XX 服务器错误

5XX的响应结果表明服务器本身发生错误

### 500 Internal Server Error

该状态码表明服务器在执行某些请求时发生了错误,有可能是Web应用存在的bug或某些临时性故障



### 503 Service Unavailable

该状态码表明服务器暂时处于超负荷或正在进行停机维护,现在无法处理请求.如果知道以上状况所持续的时间,可以写入`RetryAftrer`首部字段再返回给客户端
