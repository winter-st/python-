from multiprocessing import Queue,Value

def put_item(q,counter,item):
    q.put(item)
    with counter.get_lock():
        counter.value+=1

def get_item(q,counter):
    item=q.get()
    with counter.get_lock():
        counter.value-=1
    return item

if __name__ == '__main__':
    counter=Value('i',0)#Value是一个用于多进程共享单个值的类
    q=Queue(3)
    #放数据
    put_item(q,counter,1)
    put_item(q,counter,2)
    put_item(q,counter,3)
    print(counter.value)

    #取数据
    print(get_item(q,counter))
    print(get_item(q,counter))
    print(get_item(q,counter))
    print(counter.value)