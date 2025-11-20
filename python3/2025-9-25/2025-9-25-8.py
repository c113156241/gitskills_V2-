"""
A公司與B公司員工系統的介面不相容，C公司提供適配器進行
轉換
"""
# ===== A公司員工類（Target：客戶端期望的介面）=====
class ACpnStaff:
    """
    A公司員工
    """
    name = ""
    id = ""
    phone = ""
    def __init__(self, id):
        self.id = id
    def GetName(self):
        print("A protocol getName method...id:%s" % self.id)
        return self.name
    def SetName(self, name):
        print("A protocol setName method...id:%s" % self.id)
        self.name = name
    def GetPhone(self):
        print("A protocol getPhone method...id:%s" % self.id)
        return self.phone
    def SetPhone(self, phone):
        print("A protocol setPhone method...id:%s" % self.id)
        self.phone = phone
# ===== B公司員工類(Adaptee)=====
class BCpnStaff:
    """
    B公司員工
    """
    name = ""
    id = ""
    telephone = ""
    def __init__(self, id):
        self.id = id
    def Get_name(self):
        print("B protocol get_name method...id:%s" % self.id)
        return self.name
    def Set_name(self, name):
        print("B protocol set_name method...id:%s" % self.id)
        self.name = name
    def Get_telephone(self):
        print("B protocol get_telephone method...id:%s" % self.id)
        return self.telephone
    def Set_telephone(self, telephone):
        print("B protocol set_telephone method...id:%s" % self.id)
        self.telephone = telephone
# ===== C公司員工適配器(Adapter)=====
class CpnStaffAdapter:            #適配器 B->A
    """
    C公司提供的適配器，用來把B公司員工介
    面轉換為A公司格式
    """
    b_cpn = ""
    def __init__(self, id):
        self.b_cpn = BCpnStaff(id)
    def GetName(self):
        return self.b_cpn.Get_name()
    def GetPhone(self):
        return self.b_cpn.Get_telephone()
    def SetName(self, name):
        self.b_cpn.Set_name(name)
    def SetPhone(self, phone):
        self.b_cpn.Set_telephone(phone)
# ===== 客戶端程式=====
# ===== 業務場景=====
if __name__ == "__main__":
# A公司員工
    acpn_staff = ACpnStaff("123")    #ID="123"
    acpn_staff.SetName("X-A")        #Name="X-A"
    acpn_staff.SetPhone("10012345678")
    print("A Staff Name:%s" % acpn_staff.GetName())
    print("A Staff Phone:%s" % acpn_staff.GetPhone())
    print("=" * 40)
    # B公司員工（透過適配器）
    bcpn_staff = CpnStaffAdapter("456")
    bcpn_staff.SetName("Y-B")
    bcpn_staff.SetPhone("99987654321")
    print("B Staff Name:%s" % bcpn_staff.GetName())
    print("B Staff Phone:%s" % bcpn_staff.GetPhone())