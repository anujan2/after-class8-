import random

# create a hidden number between 1 and 100
hidden = random.randint(1, 100)

print("Guess the hidden number between 1 and 100!")

while True:
    guess = int(input("Enter your guess: "))

    if guess == hidden:
        print("Correct! You found the hidden number.")
        break
    elif guess < hidden:
        print("Too low. Try again.")
    else:
        print("Too high. Try again.")
