class StockQueryDevice:
    stock_code = "0"
    stock_price = 0.0
    
    def Login(self, usr, pwd):
        pass
    
    def SetCode(self, code):
        self.stock_code = code
    
    def QueryPrice(self):
        pass
    
    def ShowPrice(self):
        pass
    
    def OperateQuery(self, usr, pwd, code):
        if not self.Login(usr, pwd):
            return False
        self.SetCode(code)
        self.QueryPrice()
        self.ShowPrice()
        return True


class WebAStockQueryDevice(StockQueryDevice):
    def Login(self, usr, pwd):
        if usr == "myStockA" and pwd == "myPwdA":
            print("Web A:Login OK... user:%s pwd:%s" % (usr, pwd))
            return True
        else:
            print("Web A:Login ERROR... user:%s pwd:%s" % (usr, pwd))
            return False
    
    def QueryPrice(self):
        print("Web A Querying... code:%s " % self.stock_code)
        self.stock_price = 20.00
    
    def ShowPrice(self):
        print("Web A Stock Price... code:%s price:%s" % 
              (self.stock_code, self.stock_price))


class WebBStockQueryDevice(StockQueryDevice):
    def Login(self, usr, pwd):
        if usr == "myStockB" and pwd == "myPwdB":
            print("Web B:Login OK... user:%s pwd:%s" % (usr, pwd))
            return True
        else:
            print("Web B:Login ERROR... user:%s pwd:%s" % (usr, pwd))
            return False
    
    def QueryPrice(self):
        print("Web B Querying... code:%s " % self.stock_code)
        self.stock_price = 30.00
    
    def ShowPrice(self):
        print("Web B Stock Price... code:%s price:%s" % 
              (self.stock_code, self.stock_price))

## WebC 子類別
class WebCStockQueryDevice(StockQueryDevice):
    def Login(self, usr, pwd):
        if usr == "myStockC" and pwd == "myPwdC":
            print("Web C:Login OK... user:%s pwd:%s" % (usr, pwd))
            return True
        else:
            print("Web C:Login ERROR... user:%s pwd:%s" % (usr, pwd))
            return False
    
    def QueryPrice(self):
        print("Web C Querying... code:%s " % self.stock_code)
        self.stock_price = 25.5
    
    def ShowPrice(self):
        print("Web C Stock Price... code:%s price:%s" % 
              (self.stock_code, self.stock_price))


def GetStockQueryDevice(website_code):
    """根據網站代號返回對應的查詢物件"""
    website_code = website_code.upper()
    
    if website_code == "A":
        return WebAStockQueryDevice()
    elif website_code == "B":
        return WebBStockQueryDevice()
    elif website_code == "C":
        return WebCStockQueryDevice()
    else:
        return None


if __name__ == "__main__":
    # 原始測試
    print("=== 原始測試 ===")
    print("\n=== 測試 WebA 股票查詢 ===")
    web_a_query_dev = WebAStockQueryDevice()
    web_a_query_dev.OperateQuery("myStockA", "myPwdA", "12345")
    
    print("\n=== 測試 WebB 股票查詢 ===")
    web_b_query_dev = WebBStockQueryDevice()
    web_b_query_dev.OperateQuery("myStockB", "myPwdB", "67890")
    
    print("\n=== 測試 WebC 股票查詢 ===")
    web_c_query_dev = WebCStockQueryDevice()
    web_c_query_dev.OperateQuery("myStockC", "myPwdC", "99999")
    
    # 互動式選擇
    print("\n\n" + "=" * 70)
    print("=== 互動式股票查詢系統 ===")
    print("=" * 70)
    
    website = input("請輸入網站代號 (A/B/C)：").strip()
    stock_code = input("請輸入股票代碼：").strip()
    
    # 根據輸入選擇查詢物件
    query_device = GetStockQueryDevice(website)
    
    if query_device is None:
        print("錯誤：無效的網站代號")
    else:
        # 設定對應的帳號密碼
        credentials = {
            "A": ("myStockA", "myPwdA"),
            "B": ("myStockB", "myPwdB"),
            "C": ("myStockC", "myPwdC")
        }
        
        username, password = credentials[website.upper()]
        
        # 執行查詢（模板方法）
        print(f"\n=== 使用 Web{website.upper()} 查詢 ===")
        query_device.OperateQuery(username, password, stock_code)


        #1.OperateQuery() 定義股票查詢的流程 共有四個步驟：Login、SetCode、QueryPrice、ShowPrice。
