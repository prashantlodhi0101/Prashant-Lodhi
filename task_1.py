'''Q1. Create a class Employee with: (3 Marks)
• Private variable __salary = 50000
• Method increment() ® salary += 10000
• Method deduct() ® salary -= 5000
• Method get_salary() ® print salary
Create 2 objects and call all methods on both.'''

class Employee:
    __salary = 50000

    def increment(self):
        self.__salary += 10000
        print(f"Increment salary is : {self.__salary}")
    def deduct(self):
        self.__salary -= 5000
        print(f"Deducted salary is : {self.__salary}")
    def get_salary(self):
        print(f"Final salary is : {self.__salary}")

e = Employee()
e.increment()
e.deduct()
e.get_salary()
f  = Employee()
f.increment()
f.deduct()
f.get_salary()