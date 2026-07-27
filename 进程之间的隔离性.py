'''
进程可以理解为“正在运行”的程序
    打开手机或者电脑，软件从硬盘的静态文件转化为正在运行的过程 并且占用cpu运行任务
    《菜谱》---》记录步骤和说明--》程序
    按照菜谱做菜的过程===》进程==》 占用厨房灶台（cpu）要锅碗（内存） 调理（资源）
    关火===》进程结束
总结：
    多核环境：并行+并发
    单核：并发
'''
from multiprocessing import Process

age=10

def task(name,num):
    global age
    print('我是子进程')
    age+=12
    age+=num
    print(f'我是{name}.今年{age}岁')

if __name__ == '__main__':
    print('我是父进程')
    #创建
    p1=Process(target=task,args=("shuyyy",1))
    p2=Process(target=task,args=('shuyyy',2))
    #启动
    p1.start()
    p2.start()
    #等待子进程结束
    p1.join()
    p2.join()
    print(f'父进程{age}')

'''
主进程：
    定义了一个全局变量 age=10
    创建了两个子进程p1和p2，分别执行task("shuyyy",1)和task("shuyyy",2)
子进程：
    每个子进程执行时，会拷贝父进程的初始状态(age=10)

'''