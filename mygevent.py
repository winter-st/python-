'''
gevent 是基于greenlet库实现的
核心特点 遇到IO阻塞会切换
'''
import gevent
def eat(name):
    while True:
        print(f'{name}开始吃饭')
        gevent.sleep(1)
        print(f'{name}吃完了')

def sleep(name):
    while True:
        print(f'{name}开始睡觉')
        gevent.sleep(1)
        print(f'{name}睡好了')

if __name__ == '__main__':
    #构造协程
    a=gevent.spawn(eat,'winter')
    b=gevent.spawn(sleep,'sheep')
    a.join()
    b.join()