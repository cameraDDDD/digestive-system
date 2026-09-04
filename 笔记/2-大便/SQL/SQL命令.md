---
tags: [SQL]
date: 2026-07-29
source: ""
status: 大便
---

# SQL命令

## 1.打印

```sql
SELECT 1+1
```

> 简单的打印



## 2. 排序

```sql
SELECT prod_prod_price

FROM products

ORDER BY prod_price DESC

LIMIT 1;
```

> 找出最昂贵的物品

LIMIT子句必须在ORDER BY子句之后



## 3.输出时间

```sql
SELECT NOW();
```

> 输出当前日期和时间

```sql
SELECT Date(Now());
```

> 输出当前日期

 ##  4.计算发音

```sql
SELECT Soundex('Lie')=Soundex('Lee');
```



##  5.查看字符集

```sql
show create database camera;
show create table camera;
--或
show variables like 'character_%';
show variables like 'collation_%';--比较规则
```



## 6.查看表的字段类型

```sql
SHOW COLUMNS FROM records;
```

或

```sql
DESCRIBE records;
```

## 7.循环
从1到5循环
```sql
DELIMITER //

CREATE PROCEDURE five_loop()
BEGIN
    DECLARE i INT DEFAULT 1;

    WHILE i <= 5 DO
        SELECT i;  -- 模拟输出
        SET i = i + 1;
    END WHILE;
END //
CALL five_loop()//
DELIMITER ;
```

## 8.查看所有用户

```sql
USE mysql;
SELECT user FROM user;
```

