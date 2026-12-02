# اضافة خصائص خاصة بالكلاس فقط (مستقلة عن object)



class Employee:
    OBJECTS_COUNTER = 0 
    
    #* <@classmethod> تعريف دالة خاصة حصرا بالكلاس وليس بالنماذج وذلك عبر 
    @classmethod
    def print_objects_number(cls): # <=== `cls` is equivalent to `self`, both can be any-word (like: `this` from JS)
        print(cls.OBJECTS_COUNTER)
    
    def __init__(self,name, age, gender, salary, Married): 
        # `self` تأكيد خصائص الكلاس عبر 
        self.name = name
        self.age = age
        self.gender = gender
        self.salary = salary
        self.Married = Married
        Employee.OBJECTS_COUNTER += 1 
        
    def Say(self, whatToSay:str): # <---- Meth od(Behavior)
        # say what u gives him
        print(whatToSay)
     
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



Employee.print_objects_number() #*  يطبع عدد النماذج التي تنتمي للكلاس لكن بدالة خاصة بالكلاس نفسه

# # print Ahmed Object Properties
# for i in ahmed.__dict__.items():
#     print(i[0], ":", i[1])
    
# print("=========================")

# # use 
# ahmed.Say("Hello World !")