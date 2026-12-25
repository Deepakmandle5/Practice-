import random

print(random.randint(1, 100))

fruits = ["Apple", "Mango", "Banana"]

print(random.choice(fruits))
random.shuffle(fruits)

print(fruits)
