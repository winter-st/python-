import time
import os
from concurrent.futures import ProcessPoolExecutor


pools=ProcessPoolExecutor(3)
def task(num):
    pid=os.getpid()
    print(f'任务{num:2}由进程pid={pid}执行')
    time.sleep(1)
    return num+1


if __name__ == '__main__':
    # for i in range(10):
    #     #submit会返回一个Future的对象 调用其中的result方法可以获取进程执行的返回值
    #     res=pools.submit(task, i)
    #     print(res)
    #     print(res.result)
    lst=[]
    for i in range(10):
        res=pools.submit(task,i)
        print(f'任务{i}已提交')
        lst.append(res)

    pools.shutdown()
    #1.阻止新任务提交
    #2.等待所有任务完成
    #3.释放资源

    for f in lst:
        print(f'{f}的结果是{f.result()}')
