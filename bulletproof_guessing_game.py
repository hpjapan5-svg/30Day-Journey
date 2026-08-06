import random 

def robust_guessing_game():
    secret_number = random.randint(1, 10)
    attempts = 0

    print("🎯 Welcome to the Robust Guessing Game (1-10)!")

    while True:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("❌ Invalid input. Please enter a valid integer!")
            continue

        attempts += 1

        if guess < secret_number:
            print("📉 Too low! Try again.")
        elif guess > secret_number:
            print("📈 Too high! Try again.")
        else:
            print(f"🎉 Winner! You guessed it in {attempts} attempts.")
            break

# Run the final Day 3 project
robust_guessing_game()
