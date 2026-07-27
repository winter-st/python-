import time
from multiprocessing import Queue,Process
foods=['牛肉面','馄饨','饺子','米饭']
#生产者
def producer(q,name):
    for food in foods:
        q.put(food)
        print(f'厨师{name}:正在做{food}')
        time.sleep(1)
    q.put(None)  # 哨兵
    q.put(None)  # 哨兵
    print(f'{name}:出餐完毕')

def consumer(q,name):
    while True:
        value=q.get()
        if value is None:
            print(f'{name} 发现哨兵，退出')
            break
        print(f'{name}已经取餐:{value}')
        time.sleep(1)

if __name__ == '__main__':
    q_=Queue()
    p1=Process(target=producer,args=(q_,'厨师A'))
    p2=Process(target=producer,args=(q_,'厨师B'))

    c1=Process(target=consumer,args=(q_,'顾客A'))
    c2=Process(target=consumer,args=(q_,'顾客B'))

    p1.start()
    p2.start()
    c1.start()
    c2.start()

    p1.join()
    p2.join()
    c1.join()
    c2.join()

    print('所有流程已完成')