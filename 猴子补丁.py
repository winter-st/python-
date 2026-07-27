import gevent
from gevent import monkey
# 核心：猴子补丁，必须放在前面
monkey.patch_all()

def task(name):
    print(f"{name} 开始运行...")
    gevent.sleep(1)
    print(f"{name} 运行结束")

if __name__ == '__main__':
    print("--- 准备测试协程 ---")
    gevent.joinall([
        gevent.spawn(task, '羊羊1号'),
        gevent.spawn(task, '羊羊2号')
    ])