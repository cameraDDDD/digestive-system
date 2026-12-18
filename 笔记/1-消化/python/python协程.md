---
tags: [python]
date: 2026-11-10
source: ["https://www.bilibili.com/video/BV1oa411b7c9", "claude"]
status: 消化
---

# Python协程

## coroutine function

python里以async def定义、且函数体内没有yield的函数，叫coroutine function（如果有yield，则是async generator function），调用时返回一个coroutine object。**不会运行任何coroutine function里面的代码**。

```python
import asyncio

async def main():
    print('hello')
    await asyncio.sleep(1)
    print('world')

coro = main() # 一个coroutine object
```

当我们需要运行coroutine的代码时，需要进入async的模式，然后把coroutine变成一个task

想要进入async模式，我们需要一个入口函数，叫做asyncio.run()

```python
import asyncio

async def main():
    print('hello')
    await asyncio.sleep(1)
    print('world')

coro = main() # 一个coroutine object
asyncio.run(coro)
```

当asyncio.run(coro)运行时，会创建event loop，并把coro包装成task交给event loop运行

## await关键字

await一个coroutine会在**当前task中**直接执行它（类似普通的函数调用），并获取它的返回值。只有当await链的最底层遇到一个未完成的Future时，当前task才会暂停，把控制权交回event loop

```python
import asyncio
import time

async def say_after(delay, what):
    await asyncio.sleep(delay)
    print(what)

async def main():
    print(f"started at {time.strftime('%X')}")
    
    await say_after(1, 'hello')
    await say_after(2, 'world')
    
    print(f"finished at {time.strftime('%X')}")
    
asyncio.run(main())
```

上面这个程序做的如下事情

1. asyncio.run把main协程变成一个task加入event loop，此时event loop里只有main这一个task
2. 打印开始时间
3. main执行await say_after(1, 'hello')，在main这个task里直接进入say_after执行，没有创建新的task
4. say_after执行await asyncio.sleep(1)，sleep内部创建一个Future，并让event loop在1秒后把它设为完成，然后沿着await链让出控制权，main这个task暂停，控制权回到event loop
5. 一秒钟后Future完成，event loop恢复main这个task，执行流回到say_after中，say_after打印hello并返回
6. main继续执行，跟上面的过程一样运行第二个say_after
7. 第二个say_after完成后，main打印结束时间，总共耗时约**3秒**

## future

future是一个代表**将来才会有的结果**的对象，刚创建时是未完成的，被设置后才变成已完成。

task在await一个未完成的future时会暂停，把控制权交回event loop，等future完成后再由event loop恢复。前面例子里的asyncio.sleep(1)，内部就是创建一个future，让event loop在1秒后把它设为完成。

## create_task()

在上面的例子中，第二个say_after没有在第一个say_after休眠时执行，这是因为代码是顺序执行的：第一个await还没返回，`say_after(2, 'world')`这个coroutine根本还没被创建，event loop里只有main这一个task，而它正在等待，所以event loop虽然有控制权，却没有其它task可以运行，只能白白等待。因此，我们需要一种方法先将两个say_after都变成task，这样在第一个say_after休眠时就可以执行另外一个。

```python
import asyncio
import time

async def say_after(delay, what):
    await asyncio.sleep(delay)
    print(what)

async def main():
    task1 = asyncio.create_task(
        say_after(1, 'hello')
    )
    task2 = asyncio.create_task(
        say_after(2, 'world')
    )
    print(f"started at {time.strftime('%X')}")

    await task1
    await task2

    print(f"finished at {time.strftime('%X')}")

asyncio.run(main())
```

create_task会把coroutine包装成task并立即注册到event loop中，等main让出控制权时，task1和task2就可以并发运行。此时await的是task，作用是等待这个task完成并获取结果。这个版本总共耗时约**2秒**

## gather()

当我们需要同时把若干个task或coroutine加入到event loop时，可以使用gather()函数（传入的coroutine会被自动包装成task）

```python
asyncio.gather(task1, task2)
```

这个函数会返回一个**future**值，当**await这个future值**的时候，就相当于告诉event loop我**要等gather里面的每一个task都完成才可以继续**。同时，会把这些task的返回值放到一个list里，list的顺序**与传参顺序一致**，与哪个task先完成无关

```python
import asyncio
import time

async def say_after(delay, what):
    await asyncio.sleep(delay)
    return f"{what} - {delay}"

async def main():
    print(f"started at {time.strftime('%X')}")
    ret = await asyncio.gather(say_after(1, 'hello'), say_after(2, 'world'))
    print(ret)
    print(f"finished at {time.strftime('%X')}")

asyncio.run(main())
```
