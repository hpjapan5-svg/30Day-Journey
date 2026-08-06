import random 

def guessing_game():
    secret_number = random.randint(1, 20)
    guess = 0
    attempts = 0

    print("Welcome! Guess a number between 1 and 20.")

    while guess != secret_number:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else: 
            print(f"🎉 Correct! You found the number in {attempts} attempts.")

# Run the game 
guessing_game()
