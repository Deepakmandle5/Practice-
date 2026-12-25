## Parameter argument in function and its type in python
# defult parameter arguments

def sum(a=0, b=0 ,c =0):
    print("a =",a)
    print("b =",b)
    print("c =",c)
    print( "Addition is " ,a + b + c)

sum()
sum(10)
sum(10, 20) 
sum(10, 20, 30)


def display(Rollno = 0 ,name = "Default", marks = 0.0):
    print(Rollno)
    print(name)
    print(marks)
    print()

display()
display(101)
display(101, "John")
display(101, "John", 95.5)


# keyword parameter arguments

def display(Rollno,name , marks):
    print(Rollno)
    print(name)
    print(marks)
    print()

display(101, "John", 95.5)
display("john", 101, 95.5)
display(95.5, 101, "John")
display(Rollno = 101, name = "John", marks = 95.5)
display(marks = 95.5, name = "John", Rollno = 101)


# positional parameter arguments
def display(Rollno,name = "Default", marks = 0.0):
    print(Rollno)
    print(name)
    print(marks)
    print()

display(101)
display("john")
#display(name ="John")
display(95.5, 101, "John")
display(Rollno = 101, name = "John", marks = 95.5)
display(marks = 95.5, name = "John", Rollno = 101)

# menu driven program

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: Division by zero"

while True:
    print("Select operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")        

    ch= input("Enter choice (1/2/3/4/5): ")

    if ch == '1':
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Result:", add(a, b))

    elif ch == '2':
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Result:", subtract(a, b))

    elif ch == '3':
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Result:", multiply(a, b))

    elif ch == '4':
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Result:", divide(a, b))

    elif ch == '5':
        print("Exiting the program.")
        break

    else:
        print("Invalid input. Please try again.")


def isodd():
    a =int(input("Enter the number:"))
    if (a%2==0):
        print("the number is even")
    else:
        print("the number is odd")
isodd()

def isodd1(a):
    if (a%2==0):
        print("the number is even")
    else:
        print("the number is odd")
isodd1(5)
isodd1(10)

def isodd2(a):
    if (a%2==0):
        return "the number is even"
    else:
        return "the number is odd"
print(isodd2(5))
print(isodd2(10))

def isodd3(a):
    if (a%2==0):
        return True
    else:
        return False 
           
def isodd4(a):
    return a % 2 == 0

print(isodd4(5))    
