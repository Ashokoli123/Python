class Employee:
    company="Google"
    name ="Ashok"
    def show(self):
        print(f"The name is {self.name}   and the company is {self.company}")

class coder:
     language="python"
     def printlanguage(self):
          print(f"out fo al the languages here is your language:{self.language}")



class programmer(Employee,coder):
     company="ITC Infotech"
     def showlanguage(self):
            print(f"The name is {self.company} and he is good with {self.language}language")


a= Employee()
b= programmer()


b.show()
b.printlanguage()
b.showlanguage()
