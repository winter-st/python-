from threading import Lock,Thread
import time
lock1=Lock()
lock2=Lock()

def task1():
    print('task1需要资源1，并对资源1加锁')
    lock1.acquire()
    time.sleep(1.5)
    print('task1需要资源2，并对资源2加锁')
    lock2.acquire(timeout=1)#等待1s后自动释放锁2
    print('task1操作资源1和资源2')
    # lock2.release()
    lock1.release()



def task2():
    print('task2需要资源2，并对资源2加锁')
    lock2.acquire()
    time.sleep(1.5)
    print('task2需要资源1，并对资源1加锁')
    lock1.acquire(timeout=1)
    print('task2操作资源1和资源2')
    # lock1.release()
    lock2.release()


if __name__ == '__main__':
    t1=Thread(target=task1)
    t2=Thread(target=task2)

    t1.start()
    t2.start()
