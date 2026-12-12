from random_number import generate_random_number

name=input("Enter your name: ")

greeting = f"Hello, {name}! Welcome to the random number generator."

print(greeting)

min_value = int(input("Enter the minimum value: "))
max_value = int(input("Enter the maximum value: "))

lives = (max_value - min_value) // 5



random_number = generate_random_number(min_value, max_value)

while True:
    guess = int(input("Guess the random number: "))
    print(f"You have {lives} lives remaining.")
    if guess < random_number and lives > 0:
        print("Too low! Try again.")    
        lives -= 1
    elif guess > random_number and lives > 0:
        print("Too high! Try again.")
        lives -= 1
    elif lives == 0:
        print(f"Sorry, {name}. You've run out of lives. The correct number was {random_number}.")
        break
    else:
        print(f"Congratulations, {name}! You guessed the correct number: {random_number}.")
        break
