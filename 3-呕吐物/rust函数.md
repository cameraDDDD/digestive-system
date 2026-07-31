---
tags: [rust]
date: 2026-07-29
source: ""
status: 呕吐
---

# rust函数

## expect()

rust没有异常的概念,所有的异常都通过expect()这个方法来处理,如

```rust
server
	.bind("127.0.0.1:3000").expect("error binding server to address")
    .run().expect("error running server");
```

bind()和run()会返回一个Result, Result有两个类型: Err(e)和OK(v).

如果Result类型是Err(e), expect会打印包含e的消息并退出

如果结果是OK(v),expect会返回v本身