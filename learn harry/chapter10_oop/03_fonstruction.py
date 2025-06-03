class Employee:
    language="python"
    salary=12000

    def __init__(self,name,salary, language):
        self.name=name
        self.salary=salary
        self.language=language
        print("I am creating an object")

    def getInfo(self):
        print(f"tha language is{self.language}.The salary is {self.salary}")
    
    @staticmethod
    def greet():
        print("hello,good morning")


harry =Employee("harry",130000,"java")
print(harry.name,harry.salary,harry.language)



