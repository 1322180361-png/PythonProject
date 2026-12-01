# # 协程
import asyncio
import time


#
#
# async def hello_world():
#     print("hello")
#     await asyncio.sleep(1)
#     print("world")
#
#
# # 不能直接运行
# h = hello_world()
# print(h)
#
# # 调用run方法执行
# asyncio.run(hello_world())
#
#
# async def say_after(delay, what):
#     await asyncio.sleep(delay)  # 交出控制权，等待sleep执行完毕
#     print(f"{time.strftime('%X')}:{what}")
# async def main():
#     print(f"开始{time.strftime('%X')}")
#     await say_after(2,"hello") # 让出控制权，等待say_after执行完毕
#     await say_after(1,"world")
#     print(f"结束{time.strftime('%X')}")
#
# asyncio.run(main())
# async def work(name, delay):
#     print(f"{name}开始")
#     await asyncio.sleep(delay)
#     print(f"{name}结束")
#     return name
#
#
# async def main():
#     # # 并发执行work(A),work(B)
#     # res = await asyncio.gather(
#     #     work("A",1),
#     #     work("B",2),
#     # )
#     # 也可以通过task执行
#     task_a = asyncio.create_task(work("A", 1))
#     task_b = asyncio.create_task(work("B", 2))
#
#     result_a = await task_a
#     result_b = await task_b
#     print(result_a, result_b)
#
#
# print(f"开始时间{time.strftime('%X')}")
# asyncio.run(main())
# print(f"结束时间{time.strftime('%X')}")

# 最多允许两个协程同时运行
sem = asyncio.Semaphore(2)

async def limited_task(name):
    # async with sem会在进入时获取令牌，退出时释放令牌
    async with sem:
        print(f"{name}获取成功，开始执行")
        await asyncio.sleep(1)
        print(f"{name}执行结束，归还")

async def main():
    await asyncio.gather(
        limited_task("task1"),
        limited_task("task2"),
        limited_task("task3"),
        limited_task("task4")
    )

asyncio.run(main())