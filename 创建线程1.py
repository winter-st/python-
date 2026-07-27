import time
from threading import Thread

def print_number():
    for i in range(1,12):
        time.sleep(0.8)
        print(f'number:{i}')


def print_letter():
    for letter in 'ABCDEF':
        time.sleep(1.2)
        print(f'letter:{letter}')

#创建线程
t1= Thread(target=print_number)
t2= Thread(target=print_letter)

t1.start()
t2.start()

#等待
t1.join()
t2.join()

print('所有的进程结束了')



'''
    t1.start() t2.start()启动了两个线程 然后这两个线程和主线程并发执行
    t1.join() 和t2.join()都堵塞了主进程 但是t1.join()不会影响t2的
    t1 t2和主线程交替占用cpu




'''