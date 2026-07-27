import threading,time

class Mythread(threading.Thread):
    def __init__(self,name,delay):
        super(Mythread, self).__init__()
        self.name=name
        self.delay=delay

    def run(self):
        self.print_letter()
    #     print(f'线程{self.name}启动')
    #     for i in range(3):
    #         time.sleep(self.delay)
    #         print(f'{self.name}:{i}')
    #     print(f'线程{self.name}结束')

    @staticmethod
    def print_letter():
        for letter in 'ABCDEF':
            time.sleep(1.2)
            print(f'letter:{letter}')


if __name__ == '__main__':
    t1=Mythread(name='worker',delay=1)
    t2=Mythread(name='reader',delay=1.2)
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    print('主线程结束')
