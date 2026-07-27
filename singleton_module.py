class Singleton:
    def __init__(self):
        self.value='单例模式'

instance=Singleton()
print(instance)