# number_guessing.py
import random

def number_guessing_game():
    print("🎲 Welcome to the Number Guessing Game! 🎲")
    print("I'm thinking of a number between 1 and 100.")

    number_to_guess = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("\nEnter your guess (1-100): "))
            if guess < 1 or guess > 100:
                print("❌ Please enter a number between 1 and 100.")
                continue
            attempts += 1

            if guess < number_to_guess:
                print("🔼 Too low! Try again.")
            elif guess > number_to_guess:
                print("🔽 Too high! Try again.")
            else:
                print(f"✅ Correct! You guessed it in {attempts} attempts.")
                break
        except ValueError:
            print("❌ Please enter a valid number.")

def main():
    while True:
        number_guessing_game()
        play_again = input("\nWould you like to play again? (y/n): ").strip().lower()
        if play_again != 'y':
            print("👋 Thanks for playing! Goodbye.")
            break

if __name__ == "__main__":
    main()

