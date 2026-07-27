import time,threading
count=0
lock=threading.Lock()#互斥锁

def increment():
    global count
    for _ in range(20):
        # lock.acquire()
        # cur =count
        # time.sleep(0.0001)
        # count=cur+1
        # lock.release()
        with lock:
            cur = count
            print(cur)
            time.sleep(0.0000001)
            count=cur+1


if __name__ == '__main__':
    # 创建100个线程并发执行increment
    threads = [threading.Thread(target=increment) for _ in range(100)]

    # 启动
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print(f'最终计数器{count}')

