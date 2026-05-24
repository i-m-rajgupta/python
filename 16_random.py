import random

#Generate a random float between 0 and 1
random_float = random.random()
print(random_float)
print(type(random_float))

#Generate a random integer between 1 and 100
random_int = random.randint(1,100)
print(random_int)
print(type(random_int))

#Generate a random integer between 1 and 6
dice = random.randint(1,6)
print(dice)

#Generate a random choice between in a list
fruits = ["apple", "banana", "cherry","orange","mango"]
random_choice = random.choice(fruits)
print(random_choice)
print(type(random_choice))

#Generate a random float between a random float range
print(random.uniform(10.69,20.85))

#Shuffle a list
print(fruits)
random.shuffle(fruits)
print(fruits)