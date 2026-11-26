import random


MIN_NUMBER = 0
MAX_NUMBER = 100
MAX_GUESSES = 10


def play_game():
    """Play one round with a randomly selected secret number."""
    secret = random.randint(MIN_NUMBER, MAX_NUMBER)
    guesses = 0
    print(f"Guess a number from {MIN_NUMBER} to {MAX_NUMBER} in {MAX_GUESSES} tries.")

    while guesses < MAX_GUESSES:
        tries_left = MAX_GUESSES - guesses
        label = "try" if tries_left == 1 else "tries"
        try:
            guess = int(input(f"Your guess [{tries_left} {label} left]: "))
        except ValueError:
            print("Enter a whole number.")
            continue
        except (EOFError, KeyboardInterrupt):
            print("\nGame stopped.")
            return

        if not MIN_NUMBER <= guess <= MAX_NUMBER:
            print(f"Enter a number from {MIN_NUMBER} to {MAX_NUMBER}.")
            continue

        # Only a whole number in range uses an attempt.
        guesses += 1
        if guess == secret:
            label = "guess" if guesses == 1 else "guesses"
            print(f"You got it! {secret} was the number ({guesses} {label}).")
            return

        if guess < secret:
            print("Too low! Guess higher.")
        else:
            print("Too high! Guess lower.")

    print(f"Game over! The number was {secret}.")


if __name__ == "__main__":
    play_game()
