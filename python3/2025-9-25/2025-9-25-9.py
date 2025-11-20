# ===== 抽象主題=====
class Server:
    content = ""
    def Recv(self, info):
        """接收訊息"""
        pass
    def Send(self, info):
        """發送訊息"""
        pass
    def Show(self):
        """展示內容"""
        pass
# ===== 真實主題=====
class InfoServer(Server):
    def Recv(self, info):
        self.content = info
        return "recv OK!"
    def Send(self, info):
        pass  # 暫時不需要發送功能
    def Show(self):
        print("SHOW:%s" % self.content)
# ===== 抽象代理=====
class ServerProxy:
    pass
# ===== 基本代理=====
class InfoServerProxy(ServerProxy):
    server = ""
    def __init__(self, server):
        self.server = server
    def Recv(self, info):
        return self.server.Recv(info)
    def Show(self):
        self.server.Show()
# ===== 帶白名單的代理=====
class WhiteInfoServerProxy(InfoServerProxy):
    white_list = []
    def Recv(self, info):
        # 檢查資料結構是否正確
        try:
            assert type(info) == dict
        except:
            return "info structure is not correct"
        # 取得地址
        addr = info.get("addr", 0)
        # 地址不在白名單-> 拒絕訪問
        if addr not in self.white_list:
            return "Your address is not in the white list."
        else:
            # 地址允許-> 傳遞content 給真實伺服器
            content = info.get("content", "")
            return self.server.Recv(content)
# ===== 白名單操作=====
    def AddWhite(self, addr):
        self.white_list.append(addr)     
    def RmvWhite(self, addr):
        self.white_list.remove(addr)
    def ClearWhite(self):
        self.white_list = []
# ===== 業務場景=====
if __name__ == "__main__":
    # 模擬一筆資料
    info_struct = dict()
    info_struct["addr"] = 10010
    info_struct["content"] = "Hello World!"   #info_struct={"addr":10010,"content":"Hello World!"} 字典
    # 建立真實伺服器
    info_server = InfoServer()
    # 建立白名單代理
    info_server_proxy = WhiteInfoServerProxy(info_server)   # WhiteInfoServerProxy(InfoServer())
    # 第一次請求（尚未加入白名單）
    print(info_server_proxy.Recv(info_struct))
    info_server_proxy.Show()       #輸出:SHOW:
    # 加入白名單
    info_server_proxy.AddWhite(10010)     
    # 第二次請求（白名單允許）
    print(info_server_proxy.Recv(info_struct))    #輸出:recv OK!
    info_server_proxy.Show()       #輸出:SHOW:Hello World!