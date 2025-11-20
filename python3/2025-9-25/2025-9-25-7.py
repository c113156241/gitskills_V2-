# ===== 子系統類別=====
class AlarmSensor:
    def run(self):
        print("Alarm Ring...")  # 警報響起
class WaterSprinker:
    def run(self):
        print("Spray Water...")  # 噴灑滅火用水
class EmergencyDialer:
    def run(self):
        print("Dial 119...")  # 撥打緊急電話
# ===== 外觀類別=====
class EmergencyFacade:
    """
    封裝多個子系統的操作，提供統一入口
    """
    def __init__(self):
        self.alarm_sensor = AlarmSensor()
        self.water_sprinker = WaterSprinker()
        self.emergency_dialer = EmergencyDialer()
    def RunAll(self):
        """一鍵啟動所有子系統"""
        self.alarm_sensor.run()           #AlarmSensor().run()
        self.water_sprinker.run()        #WaterSprinker().run()
        self.emergency_dialer.run()      #EmergencyDialer().run()
# ===== 客戶端程式=====
if __name__ == "__main__":
    emergency_facade = EmergencyFacade()
    emergency_facade.RunAll()               # EmergencyFacade().RunAll()