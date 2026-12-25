import random

target_number = random.randint(1, 100)
attempts = 0

print("Guess the Number")
print("I'm thinking of a number between 1 and 100.")
print("Enter your guess to begin.")

while True:
    guess = input("Enter your guess: ")

    try:
        guess = int(guess)
    except ValueError:
        print("Please enter a whole number.")
        continue

    if not 1 <= guess <= 100:
        print("Please enter a number between 1 and 100.")
        continue

    attempts += 1

    if guess < target_number:
        print("Try a higher number")
    elif guess > target_number:
        print("Try a lower number")
    else:
        print(f"Correct! You guessed the number in {attempts} attempts.")
        break
