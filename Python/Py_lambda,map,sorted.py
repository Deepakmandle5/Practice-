## Lambda, map, filter and sorted functions in python

add =lambda a,b :a+b
print (add(11,22))

square = lambda c :c*c
print(square(3))
ans =square(4)
print(ans)

odd = lambda d :"Even"if d%2==0 else "Odd"

print(odd(4))

maximum = lambda a,b:a if a>b else b
print(maximum(10,20))




l0 = ["1","2","3","4"]

newlist = map(int,l0)
print(list(newlist))

l = [1,2,3,4,5,6,7,8,9]
square = lambda x: x*x

print (l)
m1 = map(square,l)
print(list(m1))

m2 = map(lambda x:x*x,l2)
print(list(m2))

l1 = [1,2,3,4,5,6,7,8,9,]

m3 = map(lambda x:x*x,l1)
m4 = filter(lambda x:x%2!=0,l1)

print(list(m3))
print(list(m4))



# intrest calculater

balance = [1200,4566,3488,1255,5000,6500]

def interest(ball):

    months =int(input("Enter month period "))

    return (ball*3/100)*months

print(balance)
m0= map (interest,balance)

print(list(m0))


#sorted function - sort in accending 

l1 = [3,5,7,4,2,8,9,7,0,1,3,5,6,]
l2 = sorted(l1)
l3 = sorted(l1, reverse=True)

print(l1)
print(l2)
print(l3)

n1 = ["viraj","jay","akash"," nayan"]
n2 = sorted(n1)
n3 = sorted(n1,reverse=True)

print(n1)
print(n2)
print(n3)


l4 = ["Akash","Rajesh","priya","Raj","om","Ram","Diya","vijay"]

l5 = sorted(l1,key = len)
l6 = sorted(l1,key = len,reverse=True)

print(l4)
print(l5)
print(l6)


n4 = [23,41,32,55,64,96]
n5 = sorted(n1,key = lambda x:x%10)

print(n4)
print(n5)


def even(n):
    return n % 2 == 0

a = [1, 2, 3, 4, 5, 6]
b = filter(even, a)
print(list(b)) # Convert filter object to a list
