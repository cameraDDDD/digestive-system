---
tags: [spring]
date: 2026-07-29
source: ""
status: 大便
---

# 如何用xml装配bean

假设有

```java
public class UserDao {
    public void save() {
        System.out.println("UserDao: Saving user...");
    }
}

public class UserService {
    private final UserDao userDao;

    // 构造器注入
    public UserService(UserDao userDao) {
        this.userDao = userDao;
    }

    public void register() {
        System.out.println("UserService: Registering user...");
        userDao.save();
    }
}

```

在 `src/main/resources/`目录下编写xml文件如

```xml
<?xml version="1.0" encoding="UTF-8"?>
<beans xmlns="http://www.springframework.org/schema/beans"
       xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
       xsi:schemaLocation="http://www.springframework.org/schema/beans 
                           https://www.springframework.org/schema/beans/spring-beans.xsd">

    <!-- 定义 UserDao Bean -->
    <bean id="userDao" class="com.example.dao.UserDao" />

    <!-- 定义 UserService Bean，并通过构造器注入 UserDao -->
    <bean id="userService" class="com.example.service.UserService">
        <constructor-arg ref="userDao" />
    </bean>

</beans>

```

即可实现将`UserDao Bean`注入到`UserService Bean`的配置

使用示例

```java
package com.example;

import com.example.service.UserService;
import org.springframework.context.ApplicationContext;
import org.springframework.context.support.ClassPathXmlApplicationContext;

public class App {
    public static void main(String[] args) {
        // context是一个spring容器,它读取了applicationContext.xml中的配置
        ApplicationContext context = new ClassPathXmlApplicationContext("applicationContext.xml");

        // 获取 UserService Bean 并根据xml手动装配
        UserService userService = (UserService) context.getBean("userService");

        // 调用方法
        userService.register();
    }
}

```

