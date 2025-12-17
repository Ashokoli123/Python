
# Example 

# class student:
#    '''this class is made for student'''
# def __init__ (self):
#     self.name = 'ashok' 
#     self.age=29
#     self.marks=98
# def talk(self):
#     print("Hello my name is",self.name)
#     print("my age is",self.age)
#     print("my marks is",self.marks)

# s=student()#this is object
# s.talk()

# class A:
#     def __init__(self):
#         print(id(self))

# s=A()
# print(id(s))

# local variable 
# class student:
#     college_name='Academia international college'
#     def __init__(self,name,roll):
#         self.name=name
#         self.roll=roll
#     def getstudent(self):
#         x=20              # local variable 
#         print("student Name:",self.name)
#         print("student roll:",self.roll)
#         print("Local variable x =", x)
#     @classmethod
#     def getcollegeinfo(cls):
#        print("college Name is",cls.college_name)
# s=student('Ashok',101)
# s.getstudent()
# student.getcollegeinfo()
      
    
import sys
class Customer:
    """this is bank system"""
    bankname="ABCD"
    def __init__(self,name,balance=0.0):
        self.name=name
        self.balance=balance
    def deposite(self,amt):
        self.balance=self.balance+amt
        print("New balance after deposite:",self.balance)
    def withdraw(self,amt):
        if amt> self.balance:
            print("Insufficient fund.Please Deposite firs")
            sys.exit()
        else :
            self.balance=self.balance -amt
            print("Balance after withdraw:",self.balance)

print()
print("welcome to ABCD bank")
print("#"*20)
name = input("Enter your name:")
c=Customer(name)
while True:
    print("d-Deposit \n w-Withdraw\n e-exit")
    option=input("Enter your option:")
    if option == 'd' or option == 'D':
        amt = float(input("Enter the amoutn you want to deposit"))
        c.deposit(amt)
    elif option == 'w' or option == 'W':
        amt= float(input("Enter the amount you want ot withdraw."))
        c.withdraw(amt)
    elif option == 'e' or option == 'E':
       print("Thank you for using out service.")
       sys.exit()
    else:
        print("Incalid option.please choose valid option.")















