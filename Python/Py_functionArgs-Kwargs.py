## *arg and **kwarg in fuctions with their arguments 
def add1(*args):
    for i in args:
        print(i , end =" ")
    print()


add1(10)
add1(10,20)
add1(10,20,30)
add1(10,20,30,40)


def add1(*args):
    sum = 0 
    for i in args:
        sum +=1
        print("Addition" , sum)



add1(10)
add1(10,20)
add1(10,20,30)
add1(10,20,30,40)

def max(*nums):
    max = nums [0]

    for i in nums:
        if i>max:
            max=i
    print("maximum no is :",max)

max(11,22,33)
max(4,5,23,45,22,55,72,11,34)


def min(*nums):
    min = nums [0]

    for i in nums:
        if i<min:
            min=i
    print("minimum no is :",min)

min(11,22,33)
min(4,5,23,45,22,55,72,11,34)

# variable len position arguments
def display(*args):#tupul ke form me store hoga
    for i in args:
        print(i)
    print()

display(12,"Jay")
display(34,"Raj",23)
display(24,"Naman",23,56.65)

#variable  len keyword argument
def display(**kwargs):#store in the form of distonary
    print(type(kwargs))
    for i in kwargs.items():
        print(i)
    print()

display(roll =12,name ="Jay")
display(roll =34,name ="Raj",marks =23)
display(roll =24,name ="Naman",age =23,marks =56.65)


def display(**kwargs):#store in the form of distonary
    print(type(kwargs))
    for i in kwargs:
        print(i, ":",kwargs[i])
    

display(roll =12,name ="Jay")
display(roll =34,name ="Raj",marks =23)
display(roll =24,name ="Naman",age =23,marks =56.65)

def display(**num):
    sum = 0
    for i in num:
        sum += num[i]
    print("Addition is ",sum)

display(a = 10, b = 20,c = 30,d = 40)

