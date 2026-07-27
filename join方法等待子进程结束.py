'''
join()的本质是一种同步机制 用于协调父进程和子进程的执行顺序
具体表现：在父进程调用子进程的join方法 然后join方法会阻塞父进程 等待子进程执行结束 join返回
不在阻塞 父进程继续执行
'''
from multiprocessing import Process
import time

def task(name,num):
    print(f'子进程下载{name}{num}')
    time.sleep(2)

if __name__ == '__main__':
    print('我是父进程')
    start_time=time.time()
    processes=[]
    for i in range(10):
        p=Process(target=task,args=('kkkkk',i+1))
        processes.append(p)
        p.start()

    for  process in processes:
        process.join()
    print(f'父进程结束{time.time()-start_time}')