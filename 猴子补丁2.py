import gevent
from gevent import monkey
from datetime import datetime
from time import sleep
#补丁尽早打
gevent.monkey.patch_all()

def task(name,delay):
    print(f'任务{name}开始，当前时间{datetime.now()}')
    sleep(delay)
    print(f'任务{name}结束，延迟了{delay}秒，当前时间{datetime.now()}')

if __name__ == '__main__':
    a=gevent.spawn(task,'1',1)
    b=gevent.spawn(task,'2',1)
    c=gevent.spawn(task,'3',1)
    print(f'当前时间{datetime.now()}')
    gevent.joinall([a,b,c])


