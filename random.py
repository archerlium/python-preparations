import random

print(random.random())  # Generates a random float between 0 and 1
print(random.random() * 100)  # Generates a random float between 0 and 100
print(random.sample(range(1, 50), 6))  # Samples 6 unique random numbers from 1 to 49


value1 = 0.7
value2 = 1
multiply = value1 * value2
plus = value2 + value1

import decimal

value1=decimal(0,7)
value2=decimal(1)

print (value1, "And ",value2)