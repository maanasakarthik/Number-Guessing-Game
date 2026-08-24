# Number guessing game
import random
# Processing random number.
secret = random.randint(1,50)
lives = 5
# Welcoming user
print("Welcome to the Number Guessing Game!")
print("Try to guess the secret number between 1 and 50.")

while lives > 0:
    print(f"\nYou have {lives} lives left.")
    guess = int(input("\nEnter your guess: "))
    if guess == secret:
        print("Congratulations! You have guessed it right!")
        break
    # Calculate how far away the guess is.
    difference = abs(guess - secret)

    if difference <= 2:
        print("Hot!")
    elif difference <= 5:
        print("Warm!")
    elif difference <= 10:
        print("Cold!")
    else:
        print("Ice Cold!")

    lives -= 1
# Telling user that Game is over.
if lives == 0:
    print(f"\nGame Over! The secret number was {secret}.")