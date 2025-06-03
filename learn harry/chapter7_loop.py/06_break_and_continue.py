for i in range(50):
    if (i== 34):
        break #exit the loop rigth now

    print(i)


for i in range(50):
    if (i==34):
        continue # skip the current iteration 
    print(i)


n=int(input("enter a number:"))
for i in range(1,11):
    print(f"{n}*{i}={n*i}")


#factorial of a number using for loop 
n=int(input("enter a number:"))
product=1

for i in range(1,n+1):
   
    product*=i
    print(f"the factorial of i is {product}")