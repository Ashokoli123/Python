class Employee:
    language="python"
    salary=12000

    def getInfo(self):
        print(f"The language is {self.language}.The salary is {self.salary}")


harry =Employee()
harry.language="java"
harry.getInfo()
