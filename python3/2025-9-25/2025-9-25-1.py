from abc import ABCMeta, abstractmethod
# 抽象產品角色
class Payment(metaclass=ABCMeta):
    @abstractmethod
    def pay(self, money):
        pass
# 具體產品角色
class ApplePay(Payment):
    def pay(self, money):
        print("ApplePay%d元" % money)
class LinePay(Payment):
    def pay(self, money):
        print("LinePay%d元" % money)
# 工廠角色
class CreatePayment:
    @classmethod
    def create_payment(cls, name):
        if name == "apple pay":
            return ApplePay()
        elif name == "line pay":
            return LinePay()
        else:
            raise TypeError("No such payment named %s." % name)
if __name__ == "__main__":
    # 客戶呼叫
    p = CreatePayment()
    payment = p.create_payment('line pay')
    payment.pay(100)