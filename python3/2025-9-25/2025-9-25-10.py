class Customer:
    customer_name = ""
    snd_way = "" # 策略
    info = ""
    phone = ""
    email = ""
    def SetPhone(self, phone):
        self.phone = phone
    def SetEmail(self, mail):
        self.email = mail
    def GetPhone(self):
        return self.phone
    def GetEmail(self):
        return self.email
    def SetInfo(self, info):
        self.info = info
    def SetName(self, name):
        self.customer_name = name
    def SetBrdWay(self, snd_way):
        """設定發送策略"""
        self.snd_way = snd_way
    def SndMsg(self):
        """發送訊息，實際邏輯交給策略類"""
        self.snd_way.send(self.info)
# ===== 抽象策略（Strategy）=====
class MsgSender:
    dst_code = ""
    def SetCode(self, code):
        self.dst_code = code
    def Send(self, info):
        pass
# ===== 具體策略（Concrete Strategy）=====
class EmailSender(MsgSender):
    def send(self, info):
        print("EMAIL_ADDRESS:%s EMAIL:%s" % (self.dst_code, info))
class textSender(MsgSender):
    def send(self, info):
        print("TEXT_CODE:%s TEXT:%s" % (self.dst_code, info))
# ===== 業務場景 =====
if __name__ == "__main__":
# 建立客戶
    customer_x = Customer()
    customer_x.SetName("CUSTOMER_X")
    customer_x.SetPhone("10023456789")
    customer_x.SetEmail("customer_x@xmail.com")
    customer_x.SetInfo("Welcome to our new party!")
    # 使用簡訊通知
    text_sender = textSender()
    text_sender.SetCode(customer_x.GetPhone())
    customer_x.SetBrdWay(text_sender)
    customer_x.SndMsg()
    # 使用郵件通知
    mail_sender = EmailSender()
    mail_sender.SetCode(customer_x.GetEmail())
    customer_x.SetBrdWay(mail_sender)
    customer_x.SndMsg()