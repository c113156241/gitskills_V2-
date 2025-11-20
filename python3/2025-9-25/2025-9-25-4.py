import threading
import time
# 單例基底類別
class Singleton(object):
    def __new__(cls, *args, **kw):
        if not hasattr(cls, "_instance"):
            orig = super(Singleton, cls)            #。這裡用於調用父類的 __new__ 方法來創建實例
            cls._instance = orig.__new__(cls, *args, **kw)
        return cls._instance
#匯流排(單例)
class Bus(Singleton):
    lock = threading.RLock()
    def SendData(self, data):
        with self.lock:  # 自動acquire() / release()
            time.sleep(3)  # 模擬耗時操作
            print(f"Sending Signal Data... {data}")
# 執行緒物件
class VisitEntity(threading.Thread):
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.my_bus = None
    def run(self):
        self.my_bus = Bus()
        self.my_bus.SendData(self.name)
if __name__ == "__main__":
    for i in range(3):
        print(f"Entity {i} begin to run...")
        my_entity = VisitEntity(f"Entity_{i}")
        my_entity.start()