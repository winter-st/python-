'''
进程消息队列 多进程之间通信 通过储存—转发的模式 解耦进程间的依赖
queue python内置标准模块 三种队列
FIFO==》先进先出 默认
LIFP==》后进先出
PriorityQueue 按优先级出队（数值越小越优先）
'''
import queue
from multiprocessing import Queue
q=Queue(3)#3指队列只能容纳3个元素
#放数据
q.put(1)
q.put(2)
q.put(3)
#q.put(4) 如果队列满了 会堵塞

try:
    q.put_nowait(4)
except queue.Full:
    print('队列已满')

print(f'队列是否装满{q.full()}')
print(f'元素个数{q.qsize()}')
#取数据
print(q.get())
print(q.get())
print(q.get())
#print(q.get()) 如果队列为空 会堵塞

try:
    q.get_nowait()
except queue.Empty:
    print('队列已空')
