---
tags: [通识]
date: 2026-08-03
source: ["https://www.runoob.com/w3cnote/yaml-intro.html",gml-5.2]
status: 大便
---

# YAML 语法要点与易错点

## 基本规则

- YAML 是**大小写敏感**的
- 用缩进表示层级关系，**只能用空格，不能用 Tab**
- `#` 开头为注释，可独占一行或跟在内容后
- 冒号后要加空格（键值对写法 `key: value`）

```yaml
person:
  name: 张三    # 缩进表示层级
  age: 25
```

## 数据类型

### 标量类型

```yaml
age: 25              # 整数
price: 19.99         # 浮点数
is_active: true      # 布尔值
value: null          # 空值（也可用 ~ 或什么都不写）
name: 张三           # 字符串可不加引号
```

### 数组 / 字典 / 嵌套

```yaml
fruits:
  - 苹果
  - 香蕉

person:
  name: 张三
  address:
    city: 北京
```

数组元素也可以是对象（常见于配置）：

```yaml
companies:
  - id: 1
    name: company1
  - id: 2
    name: company2
```

## 多行文本

- 折叠样式 `>`：换行符替换为空格，结果如 `"第一行 第二行 第三行\n"`
- 保留样式 `|`：保留原始换行符，适合脚本内容

```yaml
description: >
  这是第一行
  这是第二行
# 上面的写法等价于："这是第一行 这是第二行 这是第三行\n"
script: |
  echo "第一行"
  echo "第二行"
# 保留了换行符
```

## 锚点、引用与合并键

- `&` 定义锚点，`*` 引用锚点
- `<<` 合并键，常与锚点配合使用以减少重复

```yaml
default_settings: &defaults
  adapter: postgres
  host: localhost

development:
  <<: *defaults
  database: dev_db
```

上面的配置展开后相当于

```yaml
default_settings:
  adapter: postgres
  host: localhost

development:
  adapter: postgres
  host: localhost
  database: dev_db
```

锚点也可用在列表中，引用后相当于复制该值。

## 流式（Flow）语法

类似 JSON 的紧凑写法，适合简单数据或嵌入块式结构：

```yaml
person: {name: 张三, age: 25}
fruits: [苹果, 香蕉, 橙子]
```

## 日期与时间

必须使用 ISO 8601 格式：

```yaml
date: 2018-02-17              # yyyy-MM-dd
datetime: 2018-02-17T15:02:31+08:00
```

## 常见易错点

1. **缩进不一致**：同一层级缩进量必须完全一致，多一个空格都会报错
2. **Tab 与空格混用**：YAML 规范明确不允许 Tab 缩进，建议在编辑器中开启"将 Tab 转换为空格"
3. **特殊字符未加引号**：字符串中含 `:`、`#`、`{`、`}`、`[`、`]` 等时需要引号包裹
4. **`#` 误当注释**：如 `tag: "#重要"` 必须加引号
5. **合并键 `<<` 是 YAML 1.1 特性**：它"并非 JSON 规范的一部分，转换到 JSON 时会展开为实际内容"

## 其他注意事项

- 文件扩展名 `.yaml` 与 `.yml` 没有本质区别
- 日期和时间的格式要求严格：日期 `yyyy-MM-dd`，时间 `yyyy-MM-ddTHH:mm:ss+时区`，中间用 T 连接
