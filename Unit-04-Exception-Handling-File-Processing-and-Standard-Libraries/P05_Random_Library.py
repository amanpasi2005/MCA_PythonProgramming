import random

print("Random integer between 1 and 100 =", random.randint(1, 100))

fruits = ["apple", "banana", "mango", "grapes", "orange"]
print("Random fruit =", random.choice(fruits))

random.shuffle(fruits)
print("Shuffled list =", fruits)
