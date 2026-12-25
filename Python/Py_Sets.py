### sets in python ###

s = {2,4,2,6}
print(s)

infor = {"arun",19, False,5.3,20}

print(infor)

sets = set()
print(type(sets))

for value in infor:
    print(value)

# sets methods in python
# union(), update(), intersection(), intersection_update()
# difference(), symmetric_difference() 
s1 = {1,2,3,4,5}
s2 = {4,5,6,7,8}
print(s1)
print(s2)

print(s1.union(s2))#union of two sets

s1.update(s2)

print(s1)#update the s1 with s2

s3= s1.intersection(s2)#intersection of two sets
print(s3)
s1.intersection_update(s2)#update the s1 with intersection of s2
print(s1)

s3 = s1.difference(s2)#difference of two sets
print(s3)

s3 = s1.symmetric_difference(s2)#symmetricdifference of two sets
print(s3)

print(s1.isdisjoint(s2))#check the two sets are disjoint or not

print(s1.issubset(s2))#check the s1 is subset of s2 or not

print(s1.issuperset(s2))#check the s1 is superset of s2 or not


s1.add(45)#ADD method
print(s1)

s1.remove(45)#Remove method
print(s1)

s4=s1.pop()#pop method
print(s1)
print(s4)

s1.clear()#clear method
print(s1)

if 45 in s1:
    print("Yes")
else:
    print("No")
