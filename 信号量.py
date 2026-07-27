'''
信号量本质是一个计数器（初值为N） 以及两个原子操作：
    p操作：尝试将计数器减一 如果结果>=0 允许进程访问资源 如果<0进程等待
    v操作：将计数器加一 如果之前有进程因为p阻塞 唤醒其中一个

信号量“排队叫号的管理员”
    计数器 控制多个进程对共享资源的访问权限
'''
from multiprocessing import Process,Semaphore
import time

def room(name,sema):
    print(f'{name}尝试访问权限....')
    #请求信号量
    sema.acquire()
    print(f'{name}获取到数据库，当前并发数{3-sema.get_value()}')
    time.sleep(2)
    #释放
    print(f'{name}释放数据库连接')
    sema.release()


if __name__ == '__main__':
    #创建信号量
    sema=Semaphore(3)#最多允许3个进程同时运行
    for i in range(10):
        Process(target=room,args=(f'{i+1}',sema)).start()