

import random

def play_game():
    print("\n---->>>>>🎯 Number Guessing Game<<<<<-----")
    print("="*45)
    print("\nChoose Difficulty Level:")
    print("1. Easy (1 - 10)")
    print("2. Medium (1 - 20)")
    print("3. Hard (1 - 50)")

    choice = input("Enter choice (1/2/3): ")

    if choice == "1":
        max_number = 10
        max_attempts = 4
    elif choice == "2":
        max_number = 20
        max_attempts = 5
    elif choice == "3":
        max_number = 50
        max_attempts = 6
    else:
        print("Invalid choice! Defaulting to Easy.")
        max_number = 10
        max_attempts = 4

    secret_number = random.randint(1, max_number)
    attempts = 0

    print(f"\nGuess a number between 1 and {max_number}")
    print(f"You have {max_attempts} attempts")

    while attempts < max_attempts:
        user_input = input("Enter your guess: ")

        if not user_input.isdigit():
            print("❗ Please enter numbers only")
            continue

        guess = int(user_input)
        attempts += 1

        if guess < 1 or guess > max_number:
            print(f"Please guess between 1 and {max_number}")

        elif guess == secret_number:
            print(f"🎉 Correct! You guessed in {attempts} attempts")
            return
        else:
            print("❌ Wrong guess")

    print("\n😢 Game Over!")
    print(f"Number of attempt: {attempts} \nCorrect number was: {secret_number} ")


while True:
    play_game()
    again = input("\nPlay again? (y/n): ").lower()

    if again != "y":
        print("Thanks for playing! 👋\n")
        break
