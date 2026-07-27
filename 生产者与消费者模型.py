'''
IPC(Inter-process Communication)进程间的通信==》不同进程间传递信息的机制
    包子铺：
        角色设定：
        生产者：包子师傅 做包子
        消费者：顾客    吃包子
        队列：蒸笼      放包子
    两个关键规则：
        满了就不能继续放
        空了就等等再拿
    步骤
    1.先创造一个蒸笼===》先创造一个队列
    2.创造一个包子师傅进程
    3.启动顾客进程

    好处
    1.解耦
    2.提效
    3.灵活
'''
from multiprocessing import Process,Queue
import time
#包子师傅
def write(q):
    names=['青菜包','酸菜包','牛肉包']
    for name in names:
        q.put(name)
        print(f'生产者：添加{name}')
        time.sleep(1)
    q.put(None)#哨兵
    q.put(None)#哨兵
    print('生产者生产完成，已发送哨兵')

#顾客
def read (q,name):
    while True:
        value=q.get()
        if value is None:
            print(f'{name}已收到哨兵，退出')
            break
        print(f'{name}取出{value}')
        time.sleep(1)

if __name__ == '__main__':
    q=Queue()
    #启动生产者
    wq=Process(target=write,args=(q,))
    #消费者
    rp1=Process(target=read,args=(q,'消费者1'))
    rp2 = Process(target=read, args=(q, '消费者2'))
    wq.start()
    rp1.start()
    rp2.start()

    wq.join()
    rp1.join()
    rp2.join()

    print('父进程：所有子进程已经完成')