## dictionary in python ##


d ={"Roll":25, "Age":20,"Name":"Rahul"}

print(d)
print(type(d))

d1 = {1:"one",2:"two",3:"three"}
d2 = {"one":1,"two":2,"three":3}

print(d1)
print(d2)

d1.update({"four":4}) #add new key and value in dictionary
print(d1)

d1.update({"five":5}) #update value of key in dictionary
print(d1)


del d1["four"] #delete key and value from dictionary
print(d1)

print(d1["five"]) #access value of key from dictionary

print (d1.keys()) #access all keys from dictionary

print(d1.values()) #access all values from dictionary

print(d1.items()) #access all key and value from dictionary

for i in d1.keys(): #access all keys from dictionary using for loop
    print(i)

for i in d1.values(): #access all values from dictionary using for loop
    print(i)

for i in d1.items(): #access all key and value from dictionary using for loop
    print(i)

for x,y, in d1.items(): #access all key and value from dictionary using for loop
    print("[",x,",",y,"]")

for i in d1.keys(): #access all key and value from dictionary using for loop
    print(d1[i])

for i in d1.keys(): #access all key and value from dictionary using for loop
    print(i,":",d1[i])

print(d1["five"]) #access value of key from dictionary

print(d1.get("five")) #access value of key from dictionary using get method

d3 = d1.copy() #copy dictionary d1 to d3
print(d3)

d3.clear() #remove all key and value from dictionary
print(d3)

print(d.pop("Roll")) #remove key and value from dictionary using pop method
print(d)

print(d.popitem()) #remove last key and value from dictionary using popitem method
print(d)

x = dict.fromkeys([1,2,3,4],0)
print(x) #create dictionary from keys and values using fromkeys method


#---------------------nested dictionary-----------------------------#

list = [[12,"om"],[23,"jay"]]

dict1 ={1:{"Roll":12,"Name":"om"},2:{"Roll":24,"Name":"jay"}} 
print(dict1)

print(dict1[1]) #access value of key from nested dictionary

print(dict1[2]["Roll"]) #access value of key from nested dictionary
print(dict1[1]["Name"])


##----------------------dictionary comprehension-----------------------------#

d1 = {1:"one",2:"two",3:"three",4:"four",5:"five"}

d2 = {i : i  for i in range(1,11)} #create dictionary using dictionary comprehension)

d3 = {x : y for x,y in d1.items() if x%2==0} #create dictionary using dictionary comprehension with condition

print(d3)

l1 = ["roll","name","marks"]
l2 = [12,"jay",65.56]

student ={l1[i]:l2[i]for i in range(len(l1))} #create dictionary using dictionary comprehension with two list
print(student)

print(student.keys())
print(student.values()) 

