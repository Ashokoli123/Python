#factorial (4)=4*3*2*1

def factorial(n):
    if n==0 or n==1:
        return 1
    return n *factorial(n-1)

n=int(input("enter a number:"))
print(f"the factorial of this numbr is {factorial(n)}")
