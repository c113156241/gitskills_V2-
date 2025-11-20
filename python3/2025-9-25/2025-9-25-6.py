# ===== 抽象構件=====
class Company:   #公司
    def __init__(self, name: str):
        self.name = name
    # Composite 需要的方法（Leaf 可選擇不實作或留空）
    def Add(self, company: "Company") -> None:
        raise NotImplementedError
    def Remove(self, company: "Company") -> None:
        raise NotImplementedError
    def Display(self, depth: int) -> None:
        """以縮排顯示樹狀結構"""
        raise NotImplementedError
    def ListDuty(self) -> None:
        """列出該節點（含子節點）的職責"""
        raise NotImplementedError
# ===== Composite：公司／分公司，可包含子公司或部門=====
class ConcreteCompany(Company):
    def __init__(self, name: str):
        super().__init__(name)
        self.children: List[Company] = []   #型別提示:列表應該放置 Company類別或繼承的 物件
    def Add(self, company: Company) -> None:
        self.children.append(company)
        
    def Remove(self, company: Company) -> None:
        self.children.remove(company)
    def Display(self, depth: int) -> None:
        print("-" * depth + self.name)
        for component in self.children:
            component.Display(depth + 1)
    def ListDuty(self) -> None:
        for component in self.children:
            component.ListDuty()
# ===== Leaf：各部門（無子節點）=====
class HRDepartment(Company):
    def __init__(self, name: str):
        super().__init__(name)
    def Add(self, company: Company) -> None:
        pass
    def Remove(self, company: Company) -> None:
        pass
    def Display(self, depth: int) -> None:
        print("-" * depth + self.name)
    def ListDuty(self) -> None:
        print(f"{self.name}\t員工招募、任用與異動管理")
class FinanceDepartment(Company):
    def __init__(self, name: str):
        super().__init__(name)
    def Add(self, company: Company) -> None:
        pass
    def Remove(self, company: Company) -> None:
        pass
    def Display(self, depth: int) -> None:
        print("-" * depth + self.name)
    def ListDuty(self) -> None:
        print(f"{self.name}\t財務出納與成本管控")
class RdDepartment(Company):
    def __init__(self, name: str):
        super().__init__(name)
    def Add(self, company: Company) -> None:
        pass
    def Remove(self, company: Company) -> None:
        pass
    def Display(self, depth: int) -> None:
        print("-" * depth + self.name)
    def ListDuty(self) -> None:
        print(f"{self.name}\t產品研發與技術支援")
# ===== 範例情境建構=====
if __name__ == "__main__":
    # 總公司
    root = ConcreteCompany("HeadQuarter")
    root.Add(HRDepartment("HQ HR"))
    root.Add(FinanceDepartment("HQ Finance"))
    root.Add(RdDepartment("HQ R&D"))
    # 東部分公司
    east = ConcreteCompany("East Branch")
    east.Add(HRDepartment("East.Br HR"))       
    east.Add(FinanceDepartment("East.Br Finance"))
    east.Add(RdDepartment("East.Br R&D"))
    root.Add(east)         #加入到總公司
    # 東北分公司
    ne = ConcreteCompany("Northeast Branch")
    ne.Add(HRDepartment("Northeast.Br HR"))
    ne.Add(FinanceDepartment("Northeast.Br Finance"))
    ne.Add(RdDepartment("Northeast.Br R&D"))
    east.Add(ne)
    # 東南分公司
    se = ConcreteCompany("Southeast Branch")
    se.Add(HRDepartment("Southeast.Br HR"))
    se.Add(FinanceDepartment("Southeast.Br Finance"))
    se.Add(RdDepartment("Southeast.Br R&D"))
    east.Add(se)
    # 顯示公司樹狀結構
    print("=== 公司結構===")
    root.Display(1)
    # 列出各部門職責
    print("\n=== 各部門職責===")
    root.ListDuty()