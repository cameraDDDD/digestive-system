---
tags: [spring]
date: 2026-08-15
source: []
status: 消化
---

# spring-boot常用注解

## controller

**@RestController**

相当于 @Controller + @ResponseBody，标注在类上。表示该类所有方法的返回值直接写入 HTTP 响应体（JSON/XML），而不是跳转视图

**@RequestMapping**

将 HTTP 请求映射到对应的处理方法，可指定url路径如`@RequestMapping("/depts")`。还可以用变体限定 HTTP 的请求方式，常用变体：@GetMapping / @PostMapping / @PutMapping / @DeleteMapping

**@Slf4j**

Lombok 注解，自动生成 `private static final Logger log = LoggerFactory.getLogger(当前类.class)`。之后可直接使用 `log.info()` / `log.error()` 记录日志，省去手写 logger 声明

## mapper

**@Mapper**

MyBatis 注解，标注在 Mapper 接口上。运行时自动生成接口的**实现类**并注册为 Bean。也可以在启动类或配置类上加 @MapperScan("包路径") 统一扫描批量标注 Mapper 接口

## pojo

**@Data**

Lombok 注解，自动生成 getter/setter、toString、equals、hashCode。实体类标配，大幅减少样板代码

**@NoArgsConstructor**

Lombok 注解，生成无参构造方法 `ClassName()`

**@AllArgsConstructor**

Lombok 注解，生成包含全部字段的构造方法 `ClassName(字段1, 字段2, ...)`

