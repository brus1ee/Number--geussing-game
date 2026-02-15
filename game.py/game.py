import random

secret = random.randint(1, 100)
attempts = 0

print("I am thinking of a number between 1 and 100")

while True:
    try:
        guess = int(input("Your guess: "))
        attempts += 1

        if guess == secret:
            print(f"Correct! You guessed it in {attempts} attempts.")
            break
        elif guess < secret:
            print("Too low")
        else:
            print("Too high")

    except ValueError:
        print("Please enter a number")
