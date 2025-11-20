class User(object): 
    def __init__(self, FirstName, LastName, Age, PhoneNumber):  
        self.FirstName = FirstName 
        self.LastName = LastName 
        self.Age = Age 
        self.PhoneNumber = PhoneNumber 
    def DescribeUser(self): 
        fullName = self.FirstName + " " + self.LastName 
        print(fullName + " is " + str(self.Age) + " years old, and his phone number  is " + self.PhoneNumber + ".") 
    def GreetUser(self): 
        fullName = self.FirstName + " " + self.LastName 
        print("Hello, " + fullName + "!")


class Admin(User):
    def __init__(self, FirstName, LastName, Age, PhoneNumber):
        super().__init__(FirstName, LastName, Age, PhoneNumber)
        self.privileges = ["can add post", "can delete post", "can ban user"]
    
    def ShowPrivileges(self):
        print("管理員權限：")
        for privilege in self.privileges:
            print(f"  - {privilege}")


# 主程式
admin = Admin("John", "Doe", 30, "0912345678")
admin.DescribeUser()
admin.GreetUser()
admin.ShowPrivileges()
