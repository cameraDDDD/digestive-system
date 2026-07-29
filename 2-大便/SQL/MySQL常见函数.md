---
tags: [SQL]
date: 2026-07-29
source: ""
status: 大便
---

# MySQL常见函数

> 首字母大写的为数据聚集函数,全大写的为聚集函数

[toc]

## Date()

> 传入一个**时间类型**或'2025-5-2'样式的字符串,返回一个Date类型(在使用时自动格式化成字符串 'YYYY-MM-DD')

### 例

```sql
SELECT cust_id,order_num FROM orders WHERE Date(order_date)=Date('2005-09-01');
```

直接写

```sql
SELECT cust_id,order_num FROM orders WHERE Date(order_date)='2005-09-01';
```

也行,'05-09-01'会自动转型为Date

## AVG()

> 计算列值的平均值

### 例

```sql
SELECT AVG(prod_price) AS avg FROM products;
```

可以和DISTINCT关键字一起使用,计算不同价格的平均数

```sql
SELECT AVG(DISTINCT prod_price) AS avg FROM products;
```



## COUNT()

> 可利用COUNT函数确定表中的行数**或**符合特定条件的行的数目

### 例

计算具有电子邮件的客户计数(没有为NULL)

```sql
 SELECT COUNT(cust_email) AS num_cust FROM customers;
```

