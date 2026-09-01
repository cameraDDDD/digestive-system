---
tags: [java]
date: 2026-08-25
source: []
status: 消化
---

# MyBatis字段封装

## 驼峰命名和下划线命名

使用注解方法链接数据库时，sql语句中的字段要与接收类的字段保持一致

```java
@Mapper
public interface DeptMapper {
    /**
     * 查询所有部门数据
     */
    @Select("select id, name, create_time, update_time from dept order by update_time desc")
    List<Dept> findAll();
}
```

如果想让下划线字段匹配驼峰字段，则需在application.yml里配置

```
mybatis:
  configuration:
    map-underscore-to-camel-case: true
```

### 手动映射

使用@Results和@Result注解

```java
public List<Dept> findAll() {
	@Results({
        @Result(column = "create_time", property = "createTime"),
    	@Result(column = "update_time", property = "updateTime")
    })
    @Select("SELECT id, name, create_time, update_time FROM dept ORDER BY update_time DESC")
    return new ArrayList<>();
}
```

### 起别名

在sql语句中给字段取别名