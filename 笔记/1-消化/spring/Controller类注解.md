---
tags: [spring]
date: 2026-08-25
source: []
status: 消化
---

# Controller类注解

## 类注解

### @Slf4j

+ Lombok 提供的注解，生成一个日志对象
+ 之后可直接在代码中使用 log.info() 记录日志

### @RestController

+ 是 @Controller + @ResponseBody 的组合注解
+ 普通 Controller 跳转视图界面，RestController 方法返回的类将序列化为 json 发送给前端

### @RequestMapping("/depts")

+ 将整个类映射到对应的url路径，将类中的方法与对应路径的各种请求绑定
+ 用在类上时作为路径前缀，如类上 /depts + 方法上 /list，则完整路径为 /depts/list
+ 这个注解也可以作为方法注解，可使用@GetMapping/@PostMapping 等派生注解限定请求方式

## 字段注解

### @Autowired

+ 将 IOC 容器管理的类注入进来，可以用来注入下层的 Service 类

  ```java
  @Autowired
  private DeptService deptService;
  ```

## 方法注解

### @RequestMapping()

+ 可以携带路径，将注解下的方法映射到类路径上的某个路径，若没有参数，则映射到类路径
+ 可以通过method属性限定请求方式如`@RequestMapping(value = "/list", method = RequestMethod.GET)`也可以使用派生注解如`@GetMapping`

## 其它

+ 一般会定义统一的响应体类，在 Controller 中序列化为 json 后发送给前端
