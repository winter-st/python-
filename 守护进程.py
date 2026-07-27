'''
守护进程
    在python中 守护进程是一种特殊的子进程
    特性：在父进程终止时，守护进程会自动强制终止
    这种设计用于辅助性依赖性任务（日志监控）避免父进程推出后 子进程成为孤儿

使用daemon 设置守护进程 设置为True时 子进程会随着父进程的消亡而消亡
'''
from multiprocessing import Process
import time

def task(name):
    print(f'{name}活着')
    time.sleep(3)
    print(f'{name}消亡')


if __name__ == '__main__':
    print('我是皇帝进程')
    #创建
    p=Process(target=task,args=('太监进程',))
    #设置守护进程
    p.daemon =True
    p.start()
    time.sleep(5)
    print('皇帝进程消亡')