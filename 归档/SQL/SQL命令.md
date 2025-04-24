# SQL命令



## 常用的条件表达式

|条件  | 表达式举例1       | 表达式举例2       |      说明       |
|-----| --------------- | ---------------- | ---------------|
| 使用=判断相等| score = 80 | name = 'abc'  | 字符串需要用单引号括起来|
| 使用>判断大于| score > 80 | name > 'abc'  | 字符串比较根据ASCII码，中文字符比较根据数据库设置 |
| 使用>=判断大于或相等 | score >= 80     | name >= 'abc'    |   |      
| 使用<判断小于    | score < 80      | name <= 'abc'    |     |
| 使用<=判断小于或相等 | score <= 80     | name <= 'abc'    |    |
| 使用<>判断不相等     | score <> 80     | name <> 'abc'    |   |
| 使用LIKE判断相似     | name LIKE 'ab%' | name LIKE '%bc%' | %表示任意字符，例如'ab%'将匹配'ab'，'abc'，'abcd' |

------



## 一些最重要的 SQL 命令

+ `SELECT`- 从数据库中提取数据
+ `UPDATE`- 更新数据库中的数据
+ `DELETE`- 从数据库中删除数据
+ `INSERT INTO`- 将新数据插入数据库
+ `CREATE DATABASE`- 创建新数据库
+ `ALTER DATABASE`- 修改数据库
+ `CREATE TABLE`- 创建新表
+ `ALTER TABLE`- 修改表
+ `DROP TABLE`- 删除表
+ `CREATE INDEX`- 创建索引（搜索键）
+ `DROP INDEX`- 删除索引