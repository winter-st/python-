'''
什么是互斥锁
    互斥锁是一种同步机制 用于解决多个进程同时访问共享资源的问题（数据竞争）
    核心作用：确保同一时间只有一个进程进入临界区（访问共享资源） 从而确保资源的一致性的原子性

进程的互斥锁 可以理解为共享资源的小门锁
当多个进程同时用一份公共资源的时候 互斥锁可以保证同一时间内只有一个进程“开门”使用 避免数据竞争

互斥锁的特点：
    一对一：一把钥匙一把锁
    原子性：从开锁到关锁一气呵成
    不赌气：如果某个进程拿到锁之后 程序故障崩溃 操作系统会强行干预 解开锁 其他进程就可以拿到锁

互斥锁：智能门锁 避免争抢
'''
from multiprocessing import Process,Lock
import json,time,random
def search(name):
    '''
    查询剩余票数
    :param name:
    :return:
    '''
    with open('db.json','r',encoding='utf-8') as f:
        dic= json.load(f)

    time.sleep(2)
    print(f'{name}查到剩余票为{dic["counts"]}')

def get(name):
    '''
    购票操作
    :param name:
    :return:
    '''
    with open('db.json','r',encoding='utf-8') as f:
        dic=json.load(f)
    #先查看有没有余票
    if dic['counts']>0:
        #模拟填信息，付款
        dic['counts']-=1
        time.sleep(random.randint(1,3))
        #重新写入
        with open('db.json','w',encoding='utf-8') as f:
            json.dump(dic,f)
            print(f'{name}购票成功')
    else:
        print(f'{name}查看到没有余票')



def task_no_lock(name):
    search(name)
    get(name)



def task_lock(name,lock_):
    #查询操作并发
    search(name)
    #获取值
    lock_.acquire()
    get(name)
    #释放锁
    lock_.release()
    #上述三行等效为
    # With lock_():
    #get(name)

if __name__ == '__main__':
    #创建一把互斥锁
    lock=Lock()


    for i in range(10):
        # p=Process(target=task_no_lock,args=(f'路人{i+1}',))
        p=Process(target=task_lock,args=(f'路人{i+1}',lock))
        p.start()
    print('父进程结束')