'''
递归锁：
    一种允许同一线程多次获取同一把锁的同步机制
    核心作用: 避免单线程内重复加锁导致死锁
    内部维护了一个锁的拥有者以及锁的计数器
    当线程放锁计数器减一 知道计数器为0 其他线程才可以获得资源
    核心特点是:同一线程可以多次调用 acquire() 获取锁 且不会阻塞 但需通过相同次数的 release() 释放锁
    直到所有 “获取” 都被 “释放”，其他线程才能获取该锁

'''
from threading import Lock,Thread,RLock
import time
lock1 = lock2=RLock()#递归锁



def task1():
    lock1.acquire()#计数器加一
    print('task1需要资源1，并对资源1加锁')  # 不上锁
    time.sleep(1.5)#耗时1.5s
    print('task1需要资源2，并对资源2加锁')
    lock2.acquire()
    print('task1操作资源1和资源2')
    lock2.release()
    lock1.release()


def task2():
    lock2.acquire()
    print('task2需要资源2，并对资源2加锁')  # 不上锁
    time.sleep(1.5)
    print('task2需要资源1，并对资源1加锁')
    lock1.acquire()
    print('task2操作资源1和资源2')
    lock1.release()
    lock2.release()


if __name__ == '__main__':
    t1 = Thread(target=task1)
    t2=Thread(target=task2)


    t1.start()
    t2.start()

