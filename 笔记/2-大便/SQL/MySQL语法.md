---
tags: [SQL]
date: 2026-07-29
source: ""
status: 大便
---

# MySQL语法
> 演示数据来自[《mysql必知必会》提供的脚本](C:\Users\kevin\Desktop\学习资料\计算机相关\mysql必知必会脚本)创建的数据库
[toc]

## DISTINCT 关键字

> DISTINCT用于仅返回不同的值

`DISTINCT` 关键字只能在整个 SELECT 语句中使用一次

### 示例

```sql
SELECT DISTINCT vend_id FROM products;
```



## WHERE子句

> WHERE子句用来过滤记录,注意不要写成WHILE

### 示例

```sql
SELECT * FROM country WHERE name="China";
```

条件表达式都可以作为WHERE关键字的子句,注意sql中的`<>`表示不相等

```sql
SELECT * FROM country WHERE GNP >=90000;
```

条件表达式可以用*<条件1> AND <条件2>*表达满足条件1并且满足条件2,此外还有*<条件1> OR <条件2>*,`NOT <条件>,如

```sql
SELECT prod_name,prod_price FROM products WHERE NOT prod_price > 10;
```

输出价格不大于十的全部商品

`NOT`条件`NOT class_id = 2`其实等价于`class_id <> 2`，因此，`NOT`查询不是很常用

如果不加括号，条件运算按照`NOT`、`AND`、`OR`的优先级进行，即`NOT`优先级最高，其次是`AND`，最后是`OR`。加上括号可以改变优先级

## COUNT函数

> COUNT函数用来计算列中的行数

### 示例

```sql
SELECT COUNT(name) from country;
```

### 输出

```sql
+-------------+
| COUNT(name) |
+-------------+
|         239 |
+-------------+
1 row in set (0.01 sec)
```



## COLUMNS关键字

> 返回每个列(字段)的属性

### 示例

```sql
SHOW COLUMNS FROM products;
```

### 输出(有省略)

```sql
+------------+--------------+------+-----+---------+-------+
| Field      | Type         | Null | Key | Default | Extra |
+------------+--------------+------+-----+---------+-------+
| prod_id    | char(10)     | NO   | PRI | NULL    |       |
| vend_id    | int          | NO   | MUL | NULL    |       |
| prod_name  | char(255)    | NO   |     | NULL    |       |
| prod_price | decimal(8,2) | NO   |     | NULL    |       |
| prod_desc  | text         | YES  |     | NULL    |       |
+------------+--------------+------+-----+---------+-------+
5 rows in set (0.01 sec)
```

mySQL有DESCRIBE关键字作为SHOW COLUMNS FROM的语法糖,如` SHOW COLUMNS FROM country`等于`DESCRIBE country`

## LIMIT语句

> 返回前几行,可以用LIMIT子句

### 示例

输出前五行

```sql
SELECT prod_name FROM products LIMIT 5;
```

输出从第3行开始的四行,注意,索引从0开始,也就是输出第4,5,6,7行

```sql
SELECT prod_name FROM products LIMIT 3,4;
```

下面代码用OFFSET关键字标明开始行,作用与`SELECT prod_name FROM products LIMIT 3,4;`相同

```sql
 SELECT prod_name FROM products LIMIT 4 OFFSET 3;
```

## 完全限定表名

> 列名和表面都可以用 '.' 来完全限定

### 示例

```sql
 SELECT camera.products.prod_name FROM camera.products;
```

## ORDER BY子句

> ORDER BY子句用于按升序或降序对结果集进行排序

ORDER BY子句应在WHERE子句之后

### 示例

按商品价格升序排序

```sql
SELECT * FROM products ORDER BY prod_price;
```

使用DESC关键字进行降序排序,DESC修饰它前面的列名,与之相反的关键字是ASC,虽然没用

```sql
SELECT * FROM products ORDER BY prod_price DESC;
```

对于字符串值,ORDER BY关键字将按字母顺序排列,A的顺序默认与a相同(管理员可以修改)

通过非检索的列进行排序是完全合法的

```sql
SELECT prod_name FROM products ORDER BY prod_price DESC;
```

此外,还可以按多个列进行排序

```sql
SELECT prod_id,prod_price,prod_name FROM products
ORDER BY prod_price,prod_name;
```

上面的例子在碰到prod_price相同的列时,将按照prod_name进行排序

## BETWEEN操作符

> 搭配AND用于检查某个范围的值

### 示例

```sql
SELECT prod_name,prod_price
FROM products
WHERE prod_price BETWEEN 5 AND 10;
```

`WHERE prod_price BETWEEN 5 AND 10`其实就相当于`WHERE prod_price>=5 AND prod_price<=10`

## 空值检查

> 使用IS NULL子句搭配WHERE检测字段是否为空

示例

```sql
SELECT cust_id FROM customers
WHERE cust_email IS NULL;
```

## IN操作符

> 用于判断某个值是否属于一组值里的任意一个

相当于多个OR

## 示例

```sql
SELECT * FROM products WHERE vend_id IN (1002,1003,1004);
```

此外,IN操作符也可以结合子查询使用

### NOT操作符

> 用于否定后跟的条件表达式

可以与IN结合使用

```sql
SELECT * FROM products WHERE vend_id NOT IN (1002,1003,1004);
```

使用NOT可以使表达式的语义更加清晰

注意,使用NOT IN的底层逻辑是判断vend_id=1002 AND vend_id=1003 AND vend_id=1004,这意味着只要IN的括号中出现NULL,比如`vend_id NOT IN (1002,1003,NULL)`**整个条件直接返回 FALSE**（结果集为空）,所以NOT IN要小心使用

## LIKE操作符

> LIKE搭配pattern match(通配符模式匹配)进行搜索

%匹配任意个字符

-匹配一个字符

### 示例

```sql
SELECT prod_id,prod_name
FROM products
WHERE prod_name LIKE 'jet%';
```

可以配置MySQL使搜索区分大小写,如此则'jet%'与JetPack 1000不匹配

### 正则表达式匹配

将LIKE换成REGEXP(regex patten)将使用正则表达式进行匹配

上面的示例等价于

```sql
SELECT prod_id,prod_name
FROM products
WHERE prod_name REGEXP 'jet*';
```

匹配1-3吨铁砧

```sql
SELECT prod_name FROM products WHERE prod_name REGEXP '[123] Ton' ORDER BY prod_name;
```

匹配任意吨铁砧

```sql
SELECT prod_name FROM products WHERE prod_name REGEXP '[1-9] Ton' ORDER BY prod_name;
```



### LIKE和REGEXP的重要差别

运行两个语句

```sql
SELECT prod_name FROM products WHERE prod_name LIKE '1000';
SELECT prod_name FROM products WHERE prod_name REGEXP '1000';
```

会发现,上面的语句返回空,下面的语句匹配 JetPack 1000这是因为LIKE是是**完全匹配**模式,'1000'和列必须一模一样而REGEX是是**正则表达式**匹配,只要列中存在连续的'1000'即可匹配成功

### 匹配特殊字符

为了匹配特殊字符,需要用`\\`进行转义,如`\\.`,这是因为MySQL将`\\`视为`\`,正则表达式库再将`\.`匹配`.`

## 别名

> 查询时可以给列设置别名,别名将在打印时替换原本的列名

### 语法

```sql
SELECT 列1 别名1, 列2 别名2, 列3 别名3 FROM ...
```

也可以在列和别名之间加上AS关键字

### 示例

```sql
SELECT 1+1 '二',2+2 '四';
```

### 输出

```sql
+----+----+
| 二 | 四 |
+----+----+
|  2 |  4 |
+----+----+
1 row in set (0.00 sec)
```

使用COUNT函数时通常会设置别名

```sql
SELECT COUNT(*) prod_num FROM products;
```

别名可以作为标识符被其它子句认可

在SELECT语句中,一但表起了别名，原表名就失效了

## 拼接字段

> 可使用Concat()函数把两个列拼接起来

### 示例

```sql
SELECt Concat(prod_name,' : $',prod_price) AS prod_list 
FROM products 
ORDER BY prod_price;
```

## 日期比较

> 日期和时间采用特殊的格式存储,使用函数来处理它们

### 示例

```sql
SELECT cust_id,order_num FROM orders WHERE Date(order_date)='2005-09-01';
```

还可以比较日期是否在一段时间内

```sql
SELECT cust_id, order_num
FROM orders
WHERE Date(order_date) BETWEEN '2005-09-01' AND '2005-09-30';
```

## 分组查询

> 使用GROUP BY子句对数据进行分组,常常与聚合函数搭配使用

根据供应商分组

### 示例

```sql
SELECT vend_id, COUNT(*) AS num_prods FROM products GROUP BY vend_id;
```

### 输出

```sql
+---------+-----------+
| vend_id | num_prods |
+---------+-----------+
|    1001 |         3 |
|    1002 |         2 |
|    1003 |         7 |
|    1005 |         2 |
+---------+-----------+
```

### WITH ROLLUP关键字

使用WITH ROLLUP关键字,可以得到每个分组汇总的值

#### 示例

```sql
SELECT vend_id, COUNT(*) AS num_prods FROM products GROUP BY vend_id WITH ROLLUP;
```

#### 输出

```sql
+---------+-----------+
| vend_id | num_prods |
+---------+-----------+
|    1001 |         3 |
|    1002 |         2 |
|    1003 |         7 |
|    1005 |         2 |
|    NULL |        14 |
+---------+-----------+
```

GROUP BY可以后跟多个列,表示先按一个列分组,再按另一个列分组,列的顺序会影响层级,即

`GROUP BY GROUP BY vend_state,vend_country !=GROUP BY GROUP BY vend_country,vend_state`

## HAVING子句

> HAVING子句用来过滤分组

HAVING和WHERE类似,甚至可以替换WHERE,但WHERE没有组的概念,只能过滤不同的row,HAVING则可以过滤分组

### 示例

过滤订单数量大于一的分组

```sql
SELECT cust_id, COUNT(*) FROM orders GROUP BY cust_id HAVING COUNT(*) >= 2;
```

## 子查询

> SELECT嵌套在其它查询中,称为子查询

利用子查询进行过滤

### 示例

列出订购物品TNT2的所有用户

```sql
SELECT cust_id FROM orders WHERE order_num IN (SELECT order_num
                                              FROM orderitems
                                              WHERE prod_id='TNT2');
```

等价于

```sql
 SELECT cust_id FROM orders WHERE order_num IN (20005,20007);
```

内部的SELECT语句总是以逗号分隔的形式`(20005,20007)`传递给外部查询的WHERE子句



使用子查询的另一作用是作为计算字段

假设需要**显示customers表中每个用户的订单总数**,而订单与相应的客户ID存储在orders表中

```sql
SELECT cust_name,cust_state,(SELECT COUNT(*)
                            FROM orders
                            WHERE orders.cust_id=customers.cust_id) AS orders
FROM customers
ORDER BY cust_name;
```

上例中,对于customers中的每一行,子查询都会动态的去orders表里面计算含有该行cust_id符合的行有多少条



## 联结

> 使用联结在表与表之间建立联系

### 等值联结

#### 示例

```sql
SELECT vend_name,prod_name,prod_price FROM vendors,products 
WHERE vendors.vend_id=products.vend_id;
```

注意到,FROM子句有两个表,这代表SELECT将在两个表中查询

其中,WHERE子句不可或缺,它做的事情是将两个表配对,若没有WHERE子句,将输出两个表的笛卡尔积,检索出行的数目将是两表行数的乘积,一个表的每一行都会和另一个表的每行拼接起来

#### INNER JOIN语法

上面的联结称为等值联结,也称为内部联结,更符合标准的语法是使用INNER JOIN语法,因为它不会与WHERE过滤混淆

##### 示例

```sql
SELECT vend_name,prod_name,prod_price FROM vendors INNER JOIN products 
ON vendors.vend_id=products.vend_id;
```

这个示例的语义与上一个相同,使用INNER JOIN products显式的指明要进行联结操作,使用ON替代WHERE声明联结条件

#### 多表联结

INNER JOIN 不允许用逗号分隔一次性联结多个表,要一张一张表**逐个联结**,除非用WHERE

##### 示例

```sql
SELECT prod_name, vend_name, prod_price, quantity
FROM products
INNER JOIN orderitems ON orderitems.prod_id = products.prod_id
INNER JOIN vendors ON products.vend_id = vendors.vend_id
WHERE order_num = 20005;
```

等价于

```sql
SELECT prod_name, vend_name, prod_price, quantity
FROM products,orderitems,vendors
WHERE orderitems.prod_id = products.prod_id
AND products.vend_id = vendors.vend_id
AND order_num = 20005;
```

### 自联结

假如ID为'DTNTR'的商品出现问题,因此想要找到该供应商的其它商品,有方法

```sql
SELECT prod_id,prod_name FROM products WHERE vend_id = (SELECT vend_id
                                                       FROM products
                                                       WHERE prod_id = 'DTNTR')
```

这个方法使用了一个简单的子查询,下面是使用联结的等价方法,没有用到子查询

```sql
SELECT p1.vend_id,p1.prod_id,p1.prod_name FROM products AS p1,products AS p2 
WHERE p2.prod_id='DTNTR' AND p1.vend_id=p2.vend_id;
```

这个例子巧妙地使用别名,这个查询实际上使用了两张相同的表,这是完全合法的.在性能上,使用联结可能比子查询快得多

### 外联结

在两个表查询时,有时需要不仅返回匹配的，还保留**一边没有匹配的数据**,这就叫外联结

#### 示例

列出每个用户的订单号,**包括没有订单的客户**(订单号为NULL)

```sql
SELECT c.cust_id ,o.order_num
FROM customers AS c INNER JOIN orders AS o
ON c.cust_id = o.cust_id;
```

上例只能输出order表中有cust_id的客户,但是没有输出customers表中有cust_id的用户,不符合要求

这时候只需要把INNER JOIN改成LEFT OUTER JOIN

```sql
SELECT c.cust_id ,o.order_num
FROM customers AS c LEFT OUTER JOIN orders AS o
ON c.cust_id = o.cust_id;
```

#### 输出

```sql
+---------+-----------+
| cust_id | order_num |
+---------+-----------+
|   10001 |     20005 |
|   10001 |     20009 |
|   10002 |      NULL |
|   10003 |     20006 |
|   10004 |     20007 |
|   10005 |     20008 |
+---------+-----------+
```

由于order表没有对应的记录,所以o.order_num自动填充为NULL

**MySQL 没有 FULL OUTER JOIN**



### 使用聚集函数的联结



#### 示例

统计每个客户的**订单数**

```sql
SELECT c.cust_name,c.cust_id,COUNT(o.order_num) AS num_ord
FROM customers AS c INNER JOIN orders AS o
ON c.cust_id = o.cust_id
GROUP BY c.cust_id,c_cust_name;
```

将内连接换成外联结,就可以统计订单数为0的客户了

```sql
SELECT c.cust_name,c.cust_id,COUNT(o.order_num) AS num_ord
FROM customers AS c LEFT OUTER JOIN orders AS o
ON c.cust_id = o.cust_id
GROUP BY c.cust_id,c.cust_name;
```

如果是RIGHT OUTER JOIN呢,输出将包含orders存在的,而customers表中没有记录的cust_id,不过并不存在这种情况

## 组合查询

> 使用UNION关键字将多个查询结合起来

### 示例

```sql
SELECT vend_id,prod_id,prod_price
FROM products
WHERE prod_price<=5
UNION 
SELECT vend_id,prod_id,prod_price
FROM products
WHERE vend_id IN (1001,1002);
```

等价于

```sql
SELECT vend_id,prod_id,prod_price
FROM products
WHERE prod_price<=5 OR vend_id IN (1001,1002);
```

但是检索出来的行的顺序不同

### UNION ALL

UNION默认去除重复的行,要想返回匹配的所有行,使用UNION ALL代替UNION

### 排序

在用UNION组合查询时,**只能使用一条ORDER BY子句,它必须出现在最后一条SELECT语句之后**

像这样的语句就是非法的

```sql
SELECT vend_id,prod_id,prod_price
FROM products
WHERE prod_price<=5
ORDER BY vend_id
UNION 
SELECT vend_id,prod_id,prod_price
FROM products
WHERE vend_id IN (1001,1002);
```

必须这样写

```sql
SELECT vend_id,prod_id,prod_price
FROM products
WHERE prod_price<=5
UNION 
SELECT vend_id,prod_id,prod_price
FROM products
WHERE vend_id IN (1001,1002)
ORDER BY vend_id;
```

## 全文本搜索

> 使用全文本搜索像搜索引擎那样进行高级的数据查询

### 示例

为了进行全文本搜索,必须索引被搜索的列

```sql
SELECT note_text FROM productnotes 
WHERE Match(note_text) Against('rabbit');
```

其中Match指定要搜索的字段,**这个被搜索的字段必须被建立好索引**

Against指明要搜索的关键词

上面的搜索也可以用LIKE子句完成

```sql
SELECT note_text
FROM productnotes
WHERE note_text LIKE '%rabbit%'
```

这条SELECT语句同样检索出两行,但次序不同(也许),因为全文本搜索跟据文本的匹配程度排序,rabbit作为第三个词的匹配程度比作为第20个词的高

事实上,Match(note_text) Against('rabbit')返回一列等级值,运行命令

```sql
SELECT note_text ,Match(note_text) Against('rabbit') AS rank FROM productnotes;
```

将输出一列等级值

### 扩展查询

使用扩展查询,不仅可以检索出含Against里提到的内容的行,还可以检索出可能与该内容有关的行

#### 示例

```sql
SELECT note_text 
FROM productnotes
WHERE Match(note_text) Against('anvils' WITH QUERY EXPANSION);
```

### 布尔文本搜索

匹配出现heary但不出现以rope开头的单词的note_text

#### 示例

```sql
SELECT note_text
FROM productnotes
WHERE Match(note_text) Against('heavy -rope*' IN BOOLEAN MODE);
```



## INSERT语句

> 使用INSERT语句插入行到表中

### 示例

```sql
INSERT INTO customers
VALUES(NULL,
       'Pep E. Lapew',
       '100 Main Street',
       'Los Angeles',
       'CA',
       '90046',
       'USA',
       NULL,
       NULL);
)
```

INSERT语句一般不会展示输出

更繁琐但是更安全的写法是

```sql
INSERT INTO customers(cust_name,
                     cust_address,
                     cust_city,
                     cust_state,
                     cust_zip,
                     cust_country,
                     cust_contact,
                     cust_email)
                 VALUES('Kevin Hu',
                       'jufe',
                       'NC',
                       'JX',
                       '10086',
                       'CN',
                       NULL,
                       NULL);
```

### 插入多个行

#### 示例

```sql
INSERT INTO customers(cust_name,
                     cust_address,
                     cust_city,
                     cust_state,
                     cust_zip,
                     cust_country,
                     cust_contact,
                     cust_email)
                 VALUES('Kevin Hu',
                       'jufe',
                       'NC',
                       'JX',
                       '10086',
                       'CN',
                       NULL,
                       NULL
                       ),--用逗号分隔开
                       (
       					'Pep E. Lapew',
       					'100 Main Street',
       					'Los Angeles',
       					'CA',
       					'90046',
       					'USA',
       					NULL,
       					NULL
                      );
                       
```

要插入的每行的值用括号括起来,用逗号分隔开

单条INSERT插入多个行的性能比较高



### 插入检索出来的数据

使用INSERT SELECT语句将SELECT语句的结果插入表中

#### 示例

把custnew的所有数据导入customers

```sql
INSERT INTO customers(cust_id,
    				 cust_name,
                     cust_address,
                     cust_city,
                     cust_state,
                     cust_zip,
                     cust_country,
                     cust_contact,
                     cust_email)
                 SELECT cust_id,
                 	 cust_name,
                     cust_address,
                     cust_city,
                     cust_state,
                     cust_zip,
                     cust_country,
                     cust_contact,
                     cust_email
                     FROM custnew;
```

其中SELECT语句也可以进行WHERE过滤等操作

SELECT语句检索的列名与INSERT的列名可以不一致,因为INSERT在这种插入中根据位置匹配字段数据



## 更新数据

> 使用UPDATE语句更新表中的行,它是SQL四大语句之一

最基本的用法是UPDATE加SET子句 

### 示例

```sql
UPDATE customers 
SET cust_email = 'elmer@fudd.com'
WHERE cust_id = 10005;
```

UPDATE语句以WHERE子句结束,如果没有WHERE子句,MySQL将会用一个邮件地址更新customers表中所有行,这不是我们所希望的

可以更新一行中的多个列,只需要在每个列=值后面加逗号(除了最后一行)

```sql
UPDATE customers 
SET cust_email = 'elmer@fudd.com',
	cust_name = 'The Fudds'
WHERE cust_id = 10005;
```

## 删除数据

> 使用DELETE语句删除数据,它也是SQL的四大语句之一

DELETE语句很容易使用

### 示例

```sql
DELETE FROM customers
WHERE cust_id = 10006;
```

注意,如果没有WHERE子句,将删除表中的每一位客户(但不删除表本身)

再注意,DELETE语句删除行而不是列,要删除列,使用

```sql
ALTER TABLE 表名 
DROP COLUMN 列1,
DROP COLUMN 列2;
```



## 创建表

> 使用CREATE TABLE语句创建表

### 示例

```sql
CREATE TABLE customers
(
 cust_id		int			NOT NULL AUTO_INCREMENT ,
 cust_name		char(50)	NOT NULL ,
 cust_address	char(50)	NOT NULL ,
 cust_city		char(50)	NULL ,
 cust_state		char(5)		NULL ,
 cust_zip		char(10)	NULL ,
 cust_country	char(50)	NULL ,
 cust_contact	char(255)	NULL ,
 PRIMARY KEY (cust_id)
)ENGINE=InnoDB
```

创建新表时,若指定的表名已存在,则会报错

### 主键

主键用来标识表中的每一行字段

使用PRIMARY KEY将某一列或几列作为主键,主键可以在创建表的时候定义,也可以在创建表之后定义

### AUTO_INCREMENT

AUTO_INCREMENT是MySQL中列的一个属性,具有该属性的字段在执行INSERT操作时,MySQL将自动对该列增量,给该列赋予下一个可用的值,这样每个行都有唯一的cust_id,从而可以作为主键值

如果在INSERT语句中指定具有AUTO_INCREMENT属性的值(前提是它是唯一的),该值将被用来代替自动生成的值,且后续的增量将使用该手工插入的值

### DEFAULT

如果在插入行时没有给出值,MySQL允许指定默认值,默认值在可以在建表时用DEFAULT关键字指定

#### 示例

```sql
CREATE TABLE customers
(
 cust_id		int			NOT NULL AUTO_INCREMENT ,
 cust_name		char(50)	NOT NULL DEFAULT 'Kevin',
 cust_address	char(50)	NOT NULL ,
 cust_city		char(50)	NULL DEFAULT 'NC',
 cust_state		char(5)		NULL ,
 cust_zip		char(10)	NULL ,
 cust_country	char(50)	NULL ,
 cust_contact	char(255)	NULL ,
 PRIMARY KEY (cust_id)
)ENGINE=InnoDB
```

### 引擎

有些引擎不支持全文本搜索,有些引擎不支持事务处理,擎无完擎



## 更新表

> 可使用ALTER TABLE语句更新表定义

PS:原则上,当表存储数据后,该表就不应该被更新

### 示例

给表添加一个列

```sql
ALTER TABLE vendors
ADD vend_phone CHAR(20);
```

删除一个列

```sql
ALTER TABLE vendors
DROP COLUMN vend_phone;
```

ALTER TABLE还可以用来定义外键

```sql
ALTER TABLE orderitems
ADD CONSTRAINT fk_orderitems_orders
FOREIGN KEY (order_num) REFERENCES orders (order_num);
```

使用ALTER TABLE时应极为小心,因为数据库的更改不能撤销

## 删除表

> 使用DROP TABLE语句删除表

### 示例

```sql
DROP TABLE customer2;
```



## 重命名表

> 使用RENAME TABLE语句来重命名一个表

### 示例

```sql
RENAME TABLE customers TO cs;
```



## 视图

> 视图是虚拟的表,提供了对SELECT语句查询出来的数据的封装

查询视图的方法跟查询表几乎一致

视图可以简化复杂的SQL操作,可以看作是对表的一层抽象,视图本身不包含数据,而是基于检索出来的表的数据实现

视图中ORDER BY的优先级大于检索视图时ORDER BY的优先级

### 创建视图

使用CREATE VIEW语句创建视图

#### 示例

```sql
CREATE VIEW productcustomers AS
SELECT cust_name,cust_contact,prod_id
FROM customers,orders,orderitems
WHERE customers.cust_id = orders.cust_id
	AND orderitems.order_num = orders.order_num;
```

### 更新视图

视图是可以更新的,更新视图就相当于更新它所基于的表

视图一般用来检索,不推荐更新



## 存储过程

> 存储过程是一段封装好的 SQL 语句集合,保存在数据库中,可被多次调用执行,相当于函数

### 创建存储过程

使用CREATE PROCEDURE创建一个显示商品平均值的存储过程

#### 示例

```sql
CREATE PROCEDURE productpricing()
BEGIN
	SELECT Avg(prod_price) AS priceaverage
	FROM products;
END
```

由于mysql命令行的分隔符与MySQL语句分隔符相同,在命令行输入上面的示例时会出错,解决方法是临时改变MySQL命令行的分隔符,如下所示

```sql
DELIMITER //

CREATE PROCEDURE productpricing()
BEGIN
	SELECT Avg(prod_price) AS priceaverage
	FROM products;
END//

DELIMITER ;
```

存储过程可以显示结果,也可以把结果存储在变量里



### 调用存储过程

使用CALL执行存储过程,CALL接受存储过程的名字以及需要传递给它的参数

#### 示例

```sql
CALL productpricing();
```



### 删除存储过程

存储过程在创建之后,被保存在服务器以供使用,直至被删除,使用DROP PROCEDURE删除存储过程

#### 示例

```sql
DROP PROCEDURE productpricing;
```

如果指定的存储过程不存在,则上面这条DROP语句会抛出错误,如果想在存储过程不存在时不产生错误(而是警告),可使用

```sql
DROP PROCEDURE IF EXISTS productpricing;
```

### 使用参数

在存储过程中传入参数可以将存储过程的结果返回到变量中,所有的变量名(特指用户变量,也就是全局变量)都以@开始

如果SELECT语句中有INTO子句,则SELECT的结果不会打印在屏幕上,而是存储在变量里

#### 示例

```sql
DELIMITER //
CREATE PROCEDURE productpricing(
    OUT pl DECIMAL(8,2),
    OUT ph DECIMAL(8,2),
    OUT pa DECIMAL(8,2)
)
BEGIN
	SELECT MIN(prod_price),MAX(prod_price),AVG(prod_price)
	INTO pl, ph, pa
	FROM products;
END//
DELIMITER ;
```

DECIMAL表示一个八位小数,其中小数点后有两位

关键字OUT指出相应的参数用来从存储过程中传出一个值(只写),此外MySQL还支持IN(传递给存储过程)(只读),INOUT(对存储过程传入和传出)(允许写入和读入)类型的参数

调用含参的productpricing将产品的最小值,最大值,平均值存储到变量中

```sql
CALL productpricing(@pricelow,
                   @pricehigh,
                   @priceaverage);
```

这样做会自动创建pricelow,pricehigh,priceaverage这三个变量,可以通过SELECT语句查询它们

```sql
SELECT @pricelow,@pricehigh,@priceaverage;
```

这三个变量无法主动销毁,但可以把它们置为NULL

```sql
SET @pricelow = NULL;
--或者
SELECT NULL INTO @myVar;
```

一个更完整的存储过程的示例

```sql
DELIMITER //
-- 存储过程名:ordertotal
-- 参数: onumber = 订单号
-- 		taxable = 0 (不征税) 或 1 (如果征税)
-- 		ototal = 订单总额

CREATE PROCEDURE ordertotal(
    IN onumber INT,
    IN taxable BOOLEAN,
    OUT ototal DECIMAL(8,2)
)COMMENT '获取订单总额，可选择添加税费'
BEGIN
	-- 声明局部订单变量
 	DECLARE total DECIMAL(8,2);
 	-- 声明税率
 	DECLARE taxrate INT DEFAULT 6;
 	
 	-- 获取订单总金额(税前)
 	SELECT SUM(item_price*quantity)
 	FROM orderitems
 	WHERE order_num=onumber
 	INTO total;
 	
 	-- 如果收税
 	IF taxable THEN
 		SELECT total+(total/100*taxrate) INTO total;
 	END IF;
 	
 	-- 返回最终值
 	SELECT total INTO ototal;
 END//
DELIMITER ;
```

这个存储过程实现了可选的增加营业税的功能,其中包含了一个COMMENT值,它不是必需需的,但如果给出,它将在SHOW PROCEDURE STATUS的结果中显示出来

调用这个存储过程,不加税

```sql
CALL ordertotal(20005,0,@total);
SELECT @total;
```

获取加税的金额

```sql
CALL ordertotal(20005,1,@total);
SELECT @total;
```

### 检查存储过程

#### 示例

获取创建存储过程的语句的语句

```sql
SHOW CREATE PROCEDURE ordertotal;
```

获取包括创建时间,有谁创建等详细信息的存储过程列表

```sql
SHOW PROCEDURE STATUS LIKE 'ordertotal';
```

如果没有LIKE限制输出,将打印许多MySQL内置的存储过程

或者用WHERE子句限制输出

```sql
SHOW PROCEDURE STATUS WHERE Db='camera';
```



## 游标

> 游标指向一个SELECT结果集,用于逐行处理数据

游标只能在存储过程中声明

### 创建游标

创建游标就像创建一个存储过程中的局部变量,后跟FOR关键字加SELECT语句表示游标所指向的结果集

#### 示例

```sql
DELIMITER //
CREATE PROCEDURE processorders()
BEGIN
	DECLARE ordernumbers CURSOR
	FOR
	SELECT order_num FROM orders;
END//
DELIMITER ;
```



### 打开和关闭游标

#### 示例

打开游标

```sql
OPEN ordernumbers;
```

游标在打开时才执行SELECT查询获取数据集

关闭游标

```sql
CLOSE ordernumbers;
```

CLOSE释放游标使用的所有内部内存和资源,在MySQL中,已CLOSE的游标是不能重新OPEN的

如果不CLOSE游标,MySQL将会在到达END语句时自动关闭它



### 使用游标

在一个游标被打开后,可以使用FETCH语句分别访问它的每一行

#### 示例

```sql
DELIMITER //
CREATE PROCEDURE processorders()
BEGIN

	-- 定义一个INT变量,用来存储FETCH出的行
	DECLARE o INT;
	
	-- 定义游标,指向orders表里的ordernumbers集
	DECLARE ordernumbers CURSOR
	FOR
	SELECT order_num FROM orders;
	
	-- 打开游标
	OPEN ordernumbers;
	
	-- 获取数据集的第一行
	FETCH ordernumbers INTO o;
	
	-- 关闭游标
	CLOSE ordernumbers;

END//
DELIMITER ;
```

游标一般会配合循环来使用

```sql
DELIMITER //
CREATE PROCEDURE processorders()
BEGIN

	-- 声明局部变量
	DECLARE done BOOLEAN DEFAULT 0;
	DECLARE o INT;
	
	-- 声明游标,指向orders表里的ordernumbers集
	DECLARE ordernumbers CURSOR
	FOR
	SELECT order_num FROM orders;
	
	-- 声明 CONTINUE HANDLER
	DECLARE CONTINUE HANDLER FOR SQLSTATE '02000' SET done=1;
	
	-- 打开游标
	OPEN ordernumbers;
	
	-- 循环每一行
	REPEAT
		FETCH ordernumbers INTO o;
		-- 插入对行的处理,如打印
		SELECT o;
	UNTIL done END REPEAT;
	
	
	-- 关闭游标
	CLOSE ordernumbers;

END//
DELIMITER ;
```

其中,CONTINUE HANDLER相当于一个预先声明的异常处理机制,表示没有更多的行时,SET done为1

REPEAT UNTIL相当于一个do while语句,表示当done为1时,退出循环

完整示例

```sql
DELIMITER //
CREATE PROCEDURE processorders()
BEGIN
	DECLARE done BOOLEAN DEFAULT 0;
	DECLARE o INT;
	DECLARE t DECIMAL(8,2);
	
	DECLARE ordernumbers CURSOR
	FOR
	SELECT order_num FROM orders;
	
	DECLARE CONTINUE HANDLER FOR SQLSTATE '02000' SET done=1;
	
	DROP TABLE IF EXISTS ordertotals;
	
	CREATE TABLE IF NOT EXISTS ordertotals
		(order_num INT,total DECIMAL(8,2));
		
	OPEN ordernumbers;
	
	REPEAT
		FETCH ordernumbers INTO o;
		
		-- 调用收税存储过程进行计算
		CALL ordertotal(o,1,t);
		
		INSERT INTO ordertotals(order_num,total)
		VALUES(o,t);
	
	UNTIL done END REPEAT;
	
	CLOSE ordernumbers;
	SELECT * FROM ordertotals;
END//
DELIMITER ;
```

## 触发器

> 触发器是相应增删改这三条语句而执行的MySQL语句

MySQL触发器不支持CALL语句

### 创建触发器

#### 示例

先建一个日志表

```sql
CREATE TABLE products_log (
    prod_id char(10) PRIMARY KEY NOT NULL,    -- 对应的产品id
    message VARCHAR(255) NOT NULL,            -- 日志消息
    log_time DATETIME DEFAULT CURRENT_TIMESTAMP  -- 日志时间，默认当前时间
);
```

创建触发器,每当products表插入数据时,往日志表里插入记录

```sql
DELIMITER //
CREATE TRIGGER newproduct
AFTER INSERT ON products
FOR EACH ROW
BEGIN
    INSERT INTO products_log (prod_id,message)
    VALUES (NEW.prod_id,'Product added');
END//
DELIMITER ;
```

注意:触发器不能返回数据集,否则会报错

然后,向products插入一条数据

```sql
INSERT INTO products (prod_id, vend_id, prod_name, prod_price, prod_desc)
VALUES ('TRAP1', 1003, 'Bear Trap', 19.99, 'Bear trap, suitable for large prey');
```

可以发现,product_log表中添加了一行

下面来分析触发器的具体语法

### INSERT触发器

上面的例子是一个INSERT触发器,INSERT触发器在INSERT语句执行之前或之后执行,需要知道以下几点

+ 在INSERT触发器代码内,可引用一个名为**NEW**的虚拟表,**访问被插入的行**
+ 在**BEFORE INSERT触发器**(在INSERT前执行SQL代码)中,NEW中的值也可以被更新,也就是说允许更改被插入的值
+ 对于AUTO_INCREMENT列,NEW表中在INSERT执行之前字段的值是0,在INSERT执行之后才是新的自动生成值

#### 示例

可以获取AUTO_INCREMENT列的值,但在MySQL上会报错

```sql
CREATE TRIGGER neworder AFTER INSERT ON orders
FOR EACH ROW SELECT NEW.order_num;
```



### DELETE触发器

DELETE触发器在DELETE语句执行之前或之后执行,需要知道以下几点

+ 在DELECT触发器代码内,可以引用一个名为**OLD**的虚拟表,访问被删除的行
+ OLD中的值全是只读的,不能更新

#### 示例

将要被删除的行保存到一个存档表中

```sql
DELIMITER //
CREATE TRIGGER deleteorder BEFORE DELETE ON orders
FOR EACH ROW
BEGIN
	INSERT INTO archive_orders(order_num,order_date,cust_id)
	VALUES(OLD.order_num,OLD.order_date,OLD.cust_id);
END;
DELIMITER ;
```

因为BEGIN-END体里面只有一条语句,所以BEGIN和END标记不是必须的

为使用这个例子,需要用与orders相同的列创建一个名为archive_orders的表

使用BEFORE触发器的优点为:如果由于某种原因不能存档,DELETE语句将不会生效



### UPDATE触发器

UPDATE触发器在UPDATE语句执行之前或之后执行.需要知道以下几点

+ 在UPDATE触发器代码中,你可以引用一个名为**OLD**的虚拟表访问更新前的值,引用一个名为**NEW**的虚拟表访问要更新的值

+ 在**BEFORE UPDATE触发器**中,NEW中的值也可以被更新

+ OLD中的值全都是只读的,不能更新


#### 示例

保证插入的洲名缩写总是大写

```sql
CREATE TRIGGER updatevendor BEFORE UPDATE ON vendors
FOR EACH ROW 
SET NEW.vend_state=Upper(NEW.vend_state);
```

### 删除触发器

#### 示例

```sql
DROP TRIGGER newproduct;
```



## 事务处理

> 事务处理是一种机制,用来管理必须成批执行的MySQL操作,以保证数据库不包含不完整的操作结果,如果某条语句发生错误,则进行回退

### 关键术语

+ **事务(transaction)**:指一组SQL语句
+ **回退(rollback)**:指撤销指定SQL语句的过程
+ **提交(commit)**:指将未存储的SQL语句结果写入数据库表
+ **保留点(savepoint)**:指事物管理中的临时占位符(place-holder),你可以对它发布回退(与回退整个事务处理不同)

### 开始事务

MySQL使用下面的语句来表示事务的开始

#### 示例

```sql
START TRANSACTION
```



### 结束事务

两种方式
| 动作         | 命令        | 说明                   |
| ------------ | ----------- | ---------------------- |
| **提交事务** | `COMMIT;`   | 提交所有更改，永久生效 |
| **回滚事务** | `ROLLBACK;` | 撤销所有更改，恢复原状 |



### 使用ROLLBACK

#### 示例

```sql
SELECT * FROM ordertotals;-- 查看ordertotals表
START TRANSACTION;
DELETE FROM ordertotals;-- 删除ordertotals表中的全部行
SELECT * FROM ordertotals;-- 查看ordertotals表
ROLLBACK;-- 回滚同时结束事务
SELECT * FROM ordertotals;-- 查看ordertotals表
```

注意,**不能回退CREATE和DROP操作**,这是MySQL的一个缺陷





### 使用COMMMIT

一般的MySQL语句直接对数据库表执行,这就是所谓的隐含提交(implicit commit),即提交(写或保存)操作是自动进行的

但是,在事务处理块中,提交不会隐含地执行.为进行明确的提交,使用COMMIT语句

#### 示例

```sql
START TRANSACTION;
DELETE FROM orderitems WHERE order_num=20010;
DELETE FROM orders WHERE order_num=20010;
COMMIT;
```

上例中,因为涉及更新两个数据库表,所以使用事务处理块来保证订单不被部分删除,如果第二条DELETE失败,则第一条DELETE会被自动撤销



### 使用保留点

更复杂的事务处理可能需要部分提交或回退,这时候就需要在事务管理块中放置保留点,这样,如果需要回退,可以回退到某个保留点

#### 示例

创建保留点

```sql
SAVEPOINT delete1;
```

回退到某个保留点

```sql
ROLLBACK TO delete1;
```

保留点越多越好,因为保留点越多,越能以自己的意愿灵活地进行回退

保留点在事务处理结束后自动释放,自MySQL5以来,也可以用RELEASE SAVEPOINT明确地释放保留点

### 更改自动提交

默认情况下,在事务外执行SQL语句,默认的MySQL行为是自动提交所有更改,为指示MySQL不自动提交更改,使用以下语句

```sql
SET autocommit=0;
```

开启后,可以省略`START TRANSACTION;`

## 全球化与本地化

> MySQL处理不同语言和字符集的方法

### 术语

+ **字符集(character set)**:字母和符号的集合
+ **编码(code)**:某个字符集成员的内部表示
+ **校对(collation)**:规定字符如何比较的指令,也就是排序规则

### 字符集和校对

#### 示例

展示所有字符集

```sql
SHOW CHARACTER SET;
```

展示所有校对

```sql
SHOW COLLATION;
```

校对中,_cs表示区分大小写,_ci表示不区分大小写,如`utf8mb4_general_ci`表示支持 4 字节Unicode,不区分大小写的校对

MySQL在安装时定义一个默认的字符集和校对,此外,可以在创建数据库时,指定默认的字符集和校对,为了确定所使用的字符集和校对,可以使用以下语句

```sql
SHOW VARIABLES LIKE 'character%'; -- 列出所有以 character 开头的系统变量及其当前值

SHOW VARIABLES LIKE 'collation%'; -- 列出所有以 collation 开头的系统变量及其当前值
```

实际上,字符集很少是服务器范围的设置.不同的数据库,表,甚至不同的列可能都需要不同的字符集,而且两者都可以在创建表的时候指定

为了在建表时给表指定字符集和校对,可使用带子句的CREATE TABLE

```sql
CREATE TABLE mytable
(
    columnn1 INT,
    columnn2 VARCHAR(10)
)DEFAULT CHARACTER SET hebrew
 COLLATE hebrew_general_ci;
```

上例指定了字符集和校对

一般,MySQL如下确定使用什么样的字符集和校对

+ 如果只指定**CHARACTER SET**,则使用该字符集默认的校对
+ 如果都不指定,则使用数据库的默认字符集和校对

MySQL还允许对每个列设置字符集和校对

```sql
CREATE TABLE mytable
(
    columnn1 INT,
    columnn2 VARCHAR(10),
    columnn3 VARCHAR(10) CHARCTER SET latin1 COLLATE latin1_genneral_ci
)DEFAULT CHARACTER SET hebrew
```

校对决定了用ORDER BY子句检索出来的数据排序起重要作用,校对同样可以在SELECT语句中指定

```sql
SELECT * FROM customers
ORDER BY lastname, firstname COLLATE latin1_general_cs;
-- 将结果按lastname排序，如果lastname相同，再按firstname排序，且在对firstname排序时使用latin1_general_cs校对规则
```

除了ORDER BY子句,COLLATE还可以用于GROUP BY,HAVING,聚集函数,别名等

## 安全管理

> 数据库服务器通常包含关键的数据,确保这些数据的安全和完整需要利用访问控制进行安全管理

考虑以下内容

+ 多数用户只需要对表进行读和写,但少数用户需要能创建和删除表
+ 某些用户需要读表,但可能不需要更新表
+ 你可能想允许用户添加数据,但不允许他们删除数据
+ 某些用户(管理员)可能需要处理用户账号的权限
+ 你可能想让用户通过存储过程访问数据,但不允许他们直接访问数据
+ 你可能想根据用户登录的地点限制对某些功能的访问

以上的例子说明了一个重要的事实,即需要给用户提供他们所需的访问权,且仅提供他们所需的访问权

使用MySQL Administrator可以交互,方便地管理用户权限

在日常工作中,应该创建一系列的账号,有的用于管理,有的供用户使用,有的供开发人员使用,等等,应该严肃对待root登录的使用

### 管理用户

MySQL的用户账号和信息存储在名为mysql的数据库中,一般不需要直接访问,但现在访问一下

#### 示例

```sql
USE mysql;
SELECT user FROM user;
```

结果如下

```sql
+------------------+
| user             |
+------------------+
| mysql.infoschema |
| mysql.session    |
| mysql.sys        |
| root             |
+------------------+
```

其中,前三个用户是**MySQL自动创建的系统用户**,用于一些系统内部任务,root是超级管理员用户,具有全部权限

### 创建用户

#### 示例

```sql
CREATE USER ben IDENTIFIED BY 'password';
```

使用CREATE USER创建一个新用户账号,IDENTIFIED BY后面是这个账户的密码,是可选的,**新创建的账号没有任何权限**,它们能登录MySQL,但不能看到数据,不能执行任何数据库操作

使用RENAME USER语句重命名一个用户账号

```sql
RENAME USER ben TO bforta;
```

### 删除用户

#### 示例

```sql
DROP USER bforta;
```



### 设置访问权限

先使用SHOW GRANTS FOR查看用户已有的权限

#### 示例

```sql
SHOW GRANTS FOR ben;
```

#### 输出

```sql
+---------------------------------+
| Grants for ben@%                |
+---------------------------------+
| GRANT USAGE ON *.* TO `ben`@`%` |
+---------------------------------+
```

USAGE表示没有权限,@%表示任意主机名

为**设置权限**,使用GRANT语句

```sql
GRANT SELECT ON crashcourse.* TO ben;
```

此GRANT语句允许了用户在crashcourse库上的所有表上使用SELECT

再次执行` SHOW GRANTS FOR ben;`就可以看到权限多了一行

GRANT的反操作为REVOKE,用它来撤销特定的权限

```sql
REVOKE SELECT ON crashcourse.* FROM ben;
```

GRANT和REVOKE可在几个层次上控制访问权限

+ 整个服务器,使用GRANT ALL和REVOKE ALL
+ 整个数据库,使用ON database.*
+ 特定的表,使用ON database.table
+ 特定的列
+ 特定的存储过程

可以将多个权限用逗号分隔,同时授予用户

```sql
GRANT SELECT, INSERT ON crashcourse.* TO ben;
```

### 更改密码

使用SET PASSWORD更改口令

#### 示例

```sql
SET PASSWORD FOR ben=Password('12306');
```

新口令必须传到Password函数进行加密

在不指定用户名时,SET PASSWORD更新当前登录用户的口令



## 数据库维护

> 常见的数据库维护技巧

### 备份数据

#### 方法1

使用`mysqldump` ,这是 MySQL 自带的命令行工具,用于**导出数据库的数据和结构**,在进行常规备份前这个实用程序应正常运行,以便能正确地备份转储文件

##### 示例

备份整个数据库

```bash
mysqldump -u root -p cameradd > cameradd_backup.sql
```

这将导出 `cameradd` 数据库中的**所有表结构 + 所有数据**

默认情况下,`mysqldump` 导出的文件会被存储在当前命令行的工作目录

#### 恢复备份

##### 示例

```bash
mysql -u root -p cameradd < cameradd_backup.sql
```

#### 方法2

使用`mysqlhotcopy` ,这是一个 **MySQL 官方提供的快速物理备份工具**,适用于 **MyISAM 引擎**,不支持 InnoDB

注意:Windows 系统默认是没有 `mysqlhotcopy` 工具的，这是 Linux 环境下的 Perl 脚本工具

##### 示例

```bash
mysqlhotcopy cameradd /var/backups/mysql
```

#### 方法3

可以使用MySQL的~~BACKUP TABLE或~~SELECT INTO OUTFILE转储所有数据到某个外部文件.这两条语句都要接受将要创建的系统文件名,此系统文件必须不存在,否则会出错~~,数据可以用RESTORE TABLE来复原~~

BACKUP TABLE过时了

RESTORE TABLE是 MySQL 中一个非常冷门且有限的语句

##### 示例

导出为csv

```sql
SELECT * FROM student
INTO OUTFILE 'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/student.csv'
FIELDS TERMINATED BY ','  
ENCLOSED BY '"'  
LINES TERMINATED BY '\n';
```



#### 恢复数据

##### 示例

```sql
LOAD DATA INFILE 'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/student.csv'
INTO TABLE student
FIELDS TERMINATED BY ',' 
ENCLOSED BY '"' 
LINES TERMINATED BY '\n';
```

### 维护数据库

MySQL提供了一系列的语句,用来保证数据库的正常运行

#### 示例

检查表键是否正确

```sql
ANALYZE TABLE orders;
```

此外,CHECK TABLE用来针对许多问题对表进行检查

```sql
CHECK TABLE orders,orderitems;
```

### 日志文件

> 使用日志文件对MySQL进行调优和查错

日志文件通常存储在`C:\ProgramData\MySQL\MySQL Server 8.0\Data`中

主要的日志文件有

+ 错误日志:包含启动和关闭问题以及其它关键错误的细节通常名为hostname.err,如MSI.err
+ 查询日志:记录所有MySQL活动,通常名为hostname.log
+ 二进制日志:记录更新过数据的所有语句,通常名为hostname-bin,如MSI-bin.000067
+ 缓慢查询日志:顾名思义,此日志文件记录执行缓慢的所有查询,在确认数据库何处需要优化时很有用,通常名为`hostname-slow.log`

在查看日志前,可使用`FLUSH LOGS` 命令来刷新日志



## 改善性能

> MySQL改善性能的要点

+ MySQL是用一系列的默认设置预先配置的,这些设置开始通常是很好的.但过一段时间后可能需要调整内存分配,缓冲区大小等(为查看当前配置,可使用SHOW VARIABLES和SHOW STATUS)

+ MySQL是一个多用户多线程的DBMS,它经常同时执行多个任务,如果某一个任务执行缓慢,则所有的任务都会执行缓慢,这时,可使用SHOW PROCESSLIST显示所有的活动进程,然后可以用KILL命令终结某个特定的线程(需要管理员权限)

+ 总是有不止一种方法编写同一条SELECT语句.应试验联结,并,子查询等,找出最佳的方法

+ 使用EXPLAIN语句让MySQL解释它将如何执行一条SELECT语句,如

  ```sql
  EXPLAIN SELECT * FROM orders WHERE cust_id = 10001;
  ```

+ 一般来说,存储过程比一条一条执行语句快

+ 应该总是使用正确的数据类型

+ 绝不要检索比需求还要多的类型.换言之,不要用SELECT *(除非真正需要每个列)

+ 有的操作（包括INSERT）支持一个可选的DELAYED关键字，如果
  使用它，将把控制立即返回给调用程序，并且一旦有可能就实际
  执行该操作
  
+ 在导入数据时，应该关闭自动提交。你可能还想删除索引（包括
  FULLTEXT索引），然后在导入完成后再重建它们
  
+ 必须索引数据库表以改善数据检索的性能。确定索引什么不是一
  件微不足道的任务，需要分析使用的SELECT语句以找出重复的
  WHERE和ORDER BY子句。如果一个简单的WHERE子句返回结果所花
  的时间太长，则可以断定其中使用的列（或几个列）就是需要索
  引的对象
  
+ 你的SELECT语句中有一系列复杂的OR条件吗？通过使用多条
  SELECT语句和连接它们的UNION语句，你能看到极大的性能改
  进
  
+ 索引改善数据检索的性能，但损害数据插入、删除和更新的性能。
  如果你有一些表，它们收集数据且不经常被搜索，则在有必要之
  前不要索引它们（索引可根据需要添加和删除）
  
+ LIKE很慢。一般来说，最好是使用FULLTEXT而不是LIKE
  
+ 数据库是不断变化的实体。一组优化良好的表一会儿后可能就面
  目全非了。由于表的使用和内容的更改，理想的优化和配置也会
  改变
  
+ 最重要的规则就是,每条规则在某些条件下都会被打破
