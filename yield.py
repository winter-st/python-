'''
yield实现协程
    1.生成器
        生成器是一个可暂停和继续的函数
        普通函数 执行完了就结束了 但是生成器可中途暂停 等需要的时候再执行
        一个函数如果声明了yield关键字 就是生成器
    2.关键点
        暂停和继续：生成器函数执行到yield会暂停 下次可从暂停处继续
        双向通信：yield可以向外发送数据 也可以通过send()接收数据

'''
#模拟两个任务交替执行
import time

def funA():
    '''
    玩家A
    :return:
    '''
    r=None#开始没球
    while True:
        time.sleep(1)
        n = yield r  # 接球并抛球
        r = f'任务A执行{n}'


def funB():
    '''
    玩家B
    :return:
    '''
    r=None
    while True:
        time.sleep(2)
        n = yield r  # 接球并抛球
        r = f'任务B执行{n}'


if __name__ == '__main__':
    #构造生成器
    a=funA()
    b=funB()
    print(a,b)#<generator object funA at 0x00000174CECF8970> <generator object funB at 0x00000174CECF8890>
    #启动生成器 启动一定要一个send一个None
    a.send(None)#对a说开始
    b.send(None)#对b说开始
    # next(a)
    # next(b)

    #主循环
    while True:
        #给a发送hello a处理之后返回
        print(a.send('hello'))
        print(b.send('world'))