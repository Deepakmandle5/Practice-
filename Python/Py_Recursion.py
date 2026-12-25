## Recurssion in python ##

def factorial (n):
    if(n==0 or n==1):
        return 1
    else:

        return n * factorial(n-1)
print(factorial(5))


# fabonacci series
def fibonacci(n):
    if n<=1:
        return n
    else:
        return fibonacci(n-1)+fibonacci(n-2)
num = int(input("Enter the number of terms: "))


for i in range(10):
    print(fibonacci(i), end=" ")
