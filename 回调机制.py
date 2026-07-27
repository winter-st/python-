'''在编程中 回调是指 一段被作为参数传递给另一个函数的代码 当特定事件发生或某个操作完成后
这段作为参数传输的代码会被调用
'''
from concurrent.futures import ProcessPoolExecutor,Future
import time
pools=ProcessPoolExecutor(5)

def task(num):
    time.sleep(1)
    return num+1

def get(future:Future):
    print(f'task执行结果{future.result()}')

if __name__ == '__main__':
    for i in range(10):
        res= pools.submit(task ,i)
        res.add_done_callback(get)



'''
reult()本身是阻塞的 但是阻塞的是当前进程 等待单个任务返回
任务的过程是并发的 只是结果收集阶段是逐个调用result()
看起来像串行
'''