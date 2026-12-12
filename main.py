from random_number import generate_random_number

name=input("Enter your name: ")

greeting = f"Hello, {name}! Welcome to the random number generator."

print(greeting)

min_value = int(input("Enter the minimum value: "))
max_value = int(input("Enter the maximum value: "))

random_number = generate_random_number(min_value, max_value)