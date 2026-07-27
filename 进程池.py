'''
进程池
    创建一定数量的进程 当有任务进来执行的时候 那么进程池会找有一个空闲的进程来执行任务
    单进程处理完任务之后不会关闭 而是回到进程池中 等待下一个任务
进程池不会增加操作系统的调度难度 还节省了开闭进程的时间 在一定程度上达到并发的效果


'''

from concurrent.futures import ProcessPoolExecutor
import time
# from concurrent.futures import ThreadPoolExecutor
'''
语法：
    创建进程池
    pools=ProcessPoolExecutor(size) size表示池的大小 没有参数默认去匹配当前电脑cpu的核心数量
    提交任务
    pools.submit(task,args,kwargs)
'''

pools=ProcessPoolExecutor(10)

def task(name,num):
    print(num)
    print(f'{name}的下载任务开始')
    time.sleep(1)
    print(f'{name}的下载任务结束')


if __name__ == '__main__':
    #重复提交任务
    for i in range(20):
        pools.submit(task,f'tom{i+1}',i)