#1.创建并启动进程
from multiprocessing import Process

def test():
    print('我是子进程')

def test2(name):
    print(f'我是子进程{name}')

if __name__ == '__main__':
    print('我是母进程')
    #创建
    # p=Process(target=test)
    p1=Process(target=test2,args=('shuyyy',))

    #启动
    p1.start()
    print('主进程结束')

#创建的子程序必须放在if __name__ == '__main__':里
#如果不这样做 子进程会重新导入模块，如果不加保护，会无限创造子进程
#多进程底层实现差异
#Unix系统（Linux/macOS）fork机制 主进程的运行状态一起拷贝，子进程不会重新导入模块
#window系统 spawn机制   子进程会重新导入模块
