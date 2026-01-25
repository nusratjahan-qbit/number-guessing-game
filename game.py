import random

secret_number = random.randint(1, 10)

print("🎯 Number Guessing Game\n")
print("Guess a number between 1 and 10")

guess = int(input("Enter your guess: "))

if guess == secret_number:
    print("🎉 You guessed it right!")
else:
    print("❌ Wrong! The number was:", secret_number)

print("\n")