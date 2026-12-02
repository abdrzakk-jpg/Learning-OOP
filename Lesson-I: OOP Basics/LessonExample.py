# I Took that knowledge (OOP Basics) before.



class Employee:
    # Class Enrty function (important)
    def __init__(self,name, age, gender, salary, Married): # دالة تحوي خصائص الكائن 
        # `self` تأكيد خصائص الكلاس عبر 
        self.name = name
        self.age = age
        self.gender = gender
        self.salary = salary
        self.Married = Married
        
    #* Employee تحديد خصائص الكائن 
    def Say(self, whatToSay:str): # <---- Method(Behavior)
        # say what u gives him
        print(whatToSay)
     
    #  Another Method 
    def EmployeeCV(self):
        #* الافضل استخدام <`self`> بدلا من طباعة كل خاصية لوحدها
         for i in self.__dict__.items():
            print(i[0], ":", i[1])
    
    
# Create An Object
ahmed = Employee(
    name="Ahmed", 
    age=16, 
    gender="Male",
    salary=16000,
    Married=0)


ahmed.EmployeeCV()

# # print Ahmed Object Properties
# for i in ahmed.__dict__.items():
#     print(i[0], ":", i[1])
    
# print("=========================")

# # use 
# ahmed.Say("Hello World !")