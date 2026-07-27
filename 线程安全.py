'''
线程安全（thread safety）是多线程变成中至关重要的概念 指多个并发访问共享资源时
程序仍能正确执行并保持数据一致性的特性 若代码不满足安全性 可能导致数据混乱  程序崩溃或不可预测的结果

线程间共享数据
    和进程最大的不同 线程和线程之间是能共享数据的 进程中所有线程都共享进程的数据
    因为可以共享数据 所以线程的安全问题就出现了
'''


import threading,time

counter=0

def increment():
    global counter
    for i in range(20):
        counter+=1
        #模拟操作 读取-修改-写入
        current=counter
        time.sleep(0.0001)
        counter=current+1

if __name__ == '__main__':
    #创建100个线程并发执行increment
    threads=[threading.Thread(target=increment) for _ in range(100)]

    #启动
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print(f'最终计数器{counter}')