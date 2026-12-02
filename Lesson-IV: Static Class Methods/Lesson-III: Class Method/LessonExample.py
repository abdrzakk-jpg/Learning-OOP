# الدوال المنعزلة عن الكلاس والنموذج


class Employee:
    OBJECTS_COUNTER = 0 
    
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
         for i in self.__dict__.items():
            print(i[0], ":", i[1])
            
    @staticmethod ## نخدمو بيها برك بش نقولو بلي هاد الدالة خاطي لكلاس وخاطي النماذج المبنية عليه (هاداك علاه ماتحتاج)
    def calcAge(birth_year, current_year): ## self/cls لاتحتاج 
        return current_year - birth_year
    


print(Employee.calcAge(2008, 2026)) ## لا نحتاج لأنشاء نموذج لأستخدام الدالة
