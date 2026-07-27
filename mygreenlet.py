'''
是python的一个第三方协程库 由C语言实现
提供了比原生yield更灵活的 微线程（轻量级协程）支持
核心特点 需要手动显示切换 允许在不同函数 代码块之间自由跳转
'''
from greenlet import greenlet
import time

def funA(name):
    while True:
        print(f'{name}执行')
        time.sleep(1)
        b.switch('sheep')
def funB(name):
    while True:
        print(f'{name}执行')
        time.sleep(2)
        a.switch()

if __name__ == '__main__':
    #构造线程
    a=greenlet(funA)
    b = greenlet(funB)
    a.switch('shuyang')