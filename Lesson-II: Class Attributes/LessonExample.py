# اضافة خصائص خاصة بالكلاس فقط (مستقلة عن object)



class Employee:
    OBJECTS_COUNTER = 0 #* متغير خاص بالكلاس ومستقل عن النموذج الذي يبنى عليه
    
    # Class Enrty function (important)
    def __init__(self,name, age, gender, salary, Married): # دالة تحوي خصائص الكائن 
        # `self` تأكيد خصائص الكلاس عبر 
        self.name = name
        self.age = age
        self.gender = gender
        self.salary = salary
        self.Married = Married
        #* `OBJECTS_COUNTER` يدخل للكلاس ويجيب المتغير 
        Employee.OBJECTS_COUNTER += 1 #* اول ما يتم تجهيز `نموذج` جديد من الكلاس، يتم استدعاء متغير الكلاس و نزيدوه 1
        
    #Employee تحديد خصائص الكائن 
    def Say(self, whatToSay:str): # <---- Meth od(Behavior)
        # say what u gives him
        print(whatToSay)
     
    #  Another Method 
    def EmployeeCV(self):
        #الافضل استخدام <`self`> بدلا من طباعة كل خاصية لوحدها
         for i in self.__dict__.items():
            print(i[0], ":", i[1])
    
    
# Create An Object
ahmed = Employee(
    name="Ahmed", 
    age=16, 
    gender="Male",
    salary=16000,
    Married=0)


omar = Employee(
    name="omar", 
    age=16, 
    gender="Male",
    salary=16000,
    Married=0)


ali = Employee(
    name="ali", 
    age=16, 
    gender="Male",
    salary=16000,
    Married=0)



print(Employee.OBJECTS_COUNTER) #* Employee يطبع عدد النماذج التي تنتمي لكلاس 

# # print Ahmed Object Properties
# for i in ahmed.__dict__.items():
#     print(i[0], ":", i[1])
    
# print("=========================")

# # use 
# ahmed.Say("Hello World !")