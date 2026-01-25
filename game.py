import random

secret_number = random.randint(1, 10)

print("🎯 Number Guessing Game")
print("Guess a number between 1 and 10")


while True:
        guess = int(input("Enter your guess: "))

        if guess > 10:
            print("Please guess a number between 1 and 10")
        elif guess == secret_number:
            print("🎉 You guessed it right!")
            break
        else:
            print(f"❌ Wrong! The number was:{secret_number} \nTry again")
            
           