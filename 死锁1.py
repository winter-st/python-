'''
死锁： 指多个进程（线程）因为争夺资源而陷入相互等待的僵局
      如果灭有外力干预，卡死

死锁可以理解为'相互卡住'
    假设和死党去吃饭 桌子上一双筷子一把勺子
    你拿了筷子等着拿勺子 死党拿了勺子等着拿筷子
    这个时候 两个人都拿着手里的东西不放 又等着对方手里的东西 谁也吃不成饭
四个缺一不可的条件：
1.互斥 资源只能被一个任务使用==》筷子或勺子只能有一个被拿
2.占有且等待 任务拿着资源 又等着其他任务的资源==》拿着筷子等着死党的勺子
3.不可抢夺 资源不能被强行夺走
4.循环等待 任务形成环形等待链

解决方法
1.规定顺序
2.超时机制
'''
from threading import Lock,Thread
import time
lock1=Lock()
lock2=Lock()

def task1():
    print('task1需要资源1，并对资源1加锁')
    lock1.acquire()
    time.sleep(1.5)
    print('task1需要资源2，并对资源2加锁')
    lock2.acquire()
    print('task1操作资源1和资源2')
    lock2.release()
    lock1.release()

# def task2():
#     print('task2需要资源2，并对资源2加锁')
#     lock2.acquire()
#     time.sleep(1.5)
#     print('task2需要资源1，并对资源1加锁')
#     lock1.acquire()
#     print('task2操作资源1和资源2')
#     lock1.release()
#     lock2.release()
#
def task3():
    print('task3需要资源1，并对资源1加锁')
    lock1.acquire()
    time.sleep(1.5)
    print('task3需要资源2，并对资源2加锁')
    lock2.acquire()
    print('task3操作资源1和资源2')
    lock2.release()
    lock1.release()

if __name__ == '__main__':
    t1=Thread(target=task1)
    # t2=Thread(target=task2)
    t3=Thread(target=task3)

    t1.start()
    # t2.start()
    t3.start()
    