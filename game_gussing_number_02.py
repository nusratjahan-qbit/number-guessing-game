print(f"\n------>>>>🎯 Number Guessing Game<<<<------\n")
import random

secret_number = random.randint(1, 10)
attempts = 0
max_attempts = 4

print("Guess a number between 1 and 10")
print("You have only 4 attempts")

while True:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess < 1 or guess > 10:
        print("Please guess a number between 1 and 10")

    elif guess == secret_number:
        print("🎉 You guessed it right!")
        print("Number of attempts:", attempts)
        break

    else:
        print("❌ Wrong guess")

    if attempts == max_attempts:
        print("😢 Game Over!")
        print(f"Number of attempts: {attempts} \nThe correct number was: {secret_number}")
        # print("The correct number was:", secret_number)
        # print("Number of attempts:", attempts)
        break
