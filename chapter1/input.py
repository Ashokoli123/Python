#inheritance (IS-A relation)

# The process of creting new class based
#on some existiong calsses is called inheritance.

# class p:
#     def m(self):
#         print("This is a method of class of p")
# class C(p):
#     def m1(self):
#         print("This is m1 metho of calss c")
# c=C()
# c.m()
# c.m1()


# class P:
#     a = 10              
#     def __init__(self):
#         self.b = 20     
#     def m1(self):
#         print("This is instance method")
#     @classmethod
#     def m2(cls):
#         print("This is class method")
#     @staticmethod
#     def m3():
#         print("This is static method")
# class C(P):
#     pass
# c = C()
# c.m1()
# c.m2()
# c.m3()
# print(c.a)
# print(c.b)


#super class

# class person:
#     def __init__(self,name,age):
#         self.name =name
#         self.age=age
#     def m1(self):
#         print("Employee Name",self.name)
#         print("Employee age",self.age)
# class employee(person):
#     def __init__(self,name,age,eno,esal):
#         super(). __init__(name,age)
#         self.eno=eno
#         self.esal=esal
#     def m2(self):
#         print("Employee Name ",self.name)
#         print("Employee age:",self.age)
#         print("Employee NUmber",self.eno)
#         print("Employee salary",self.esal)
# e=employee("Ram",47,"e123",45000)
# e.m2()
 
# class p1():
#     def m1(self):
#         print("this is first parent class ")
# class p2():
#     def m1(self):
#         print("This is second parent class")
# class c(p2,p1):
#     def m2(self):
#         print("this is a child class")

# C=c()
# C.m1()


# #single inheritance
# class P:
#     def m1(self):
#         print("parent class")
# class C(P):
#     def m2(self):
#         print("child class")

# c=C()
# c.m1()
# c.m2()

#multilevel inheritance

# class P:
#     def m1(self):
#         print("Parent calss")
# class C(P):
#     def m2(self):
#         print("child method")
# class D(C):
#     def m3(self):
#         print("child child method")

# d=D()
# d.m1()
# d.m2()
# d.m3()

# Hierarchical Inheritance

# class P:
#     def m1(self):
#         print("Parent class")
# class C1(P):
#     def m2(self):
#         print("This is first child")
# class C2(P):
#     def m3(self):
#         print("This is second child")

# c=C1()
# c.m1()
# c.m2()
# d=C2()
# d.m1()
# d.m3()



#Multiple INheritance

# class P1():
#     def m1(self):
#         print("parent 1 method")
# class P2():
#     def m2(self):
#         print("Parent 2 method")
# class C(P1,P2):
#     def m3(self):
#         print("This is child class method")    
# c=C()
# c.m1()
# c.m2()
# c.m3()

# Hybrit Inheritance
class A:
    def m(self):
        print("A class method")
class B(A):
    def m1(self):
        print("B class method")
class C(B):
    def m2(self):
        print("c calss method")
class D(C):
    def m3(self):
        print("d class method")

d=D()
d.m3()
d.m()


















