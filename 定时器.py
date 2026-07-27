from datetime import datetime
from threading import Timer

def task():
    print('任务开始执行 时间')
    print(datetime.now())

if __name__ == '__main__':
    print('子任务开始执行时间:')
    print(datetime.now())
    Timer(3,task).start()


'''
Timer 异步定时器
    创建一个新的线程 在指定时间后执行函数 非阻塞 主线程继续执行
time.sleep() 同步阻塞
    调用之后 当前线程暂停 后续代码执行必须是休眠结束之后
    


'''