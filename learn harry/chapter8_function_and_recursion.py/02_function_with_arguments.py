def goodDay(name):
    print("Good Day,"+ name)#name is a parameter 

goodDay("SUmit")

#multiple arguments in funciton 

def goodDay(name,ending):
    print("Good Day,"+ name)
    print(ending)
    return "done"

a = goodDay("sumit","Have a nice day")
print(a)
goodDay("Ashok","thank you")