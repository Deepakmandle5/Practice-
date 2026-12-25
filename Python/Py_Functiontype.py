##function and its type in python
# 1. without parameters and without return type

def sum():
    a = int (input("Enter the value :"))
    b = int (input("Enter the value :"))
    c = a + b
    print("Sum is:", c)

print("Sum of two numbers is:-")
sum()
print("Sum of two numbers is:")
sum()

# 2. without parameters and with return type

def sum1():
    a = int (input("Enter the value :"))
    b = int (input("Enter the value :"))
    c = a + b
    return c

print("Sum of two numbers is:-")
result = sum1()#store for future refrances

print("Sum of two numbers is:", result)


# 3. with parameters and without return type

def sum2(a, b):
    c = a + b
    print("Sum is:", c)

print("Sum of two numbers is:-")
sum2(5, 10)
sum2(20, 30)

a = int(input("Enter the value :"))
b = int(input("Enter the value :")) 
sum2(a, b)


# 4. with parameters and with return type

def sum3(a, b):
    c = a + b
    return c  

print(sum3(5, 10))
result = sum3(20, 30)
print("Sum of two numbers is:", result)

a = int(input("Enter the value :"))
b = int(input("Enter the value :")) 
print("Sum of two numbers is:", sum3(a, b))



# function for odd even
def isodd():
    a =int(input("Enter the number:"))
    if (a%2==0):
        print("the number is even")
    else:
        print("the number is odd")
isodd()
