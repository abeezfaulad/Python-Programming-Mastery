"""Play a number guessing game with input validation."""

import random


def play() -> int:
    secret, attempts = random.randint(1, 100), 0
    while True:
        try:
            guess = int(input("Guess (1-100): "))
        except ValueError:
            print("Enter a whole number.")
            continue
        if not 1 <= guess <= 100:
            print("Choose 1 through 100.")
            continue
        attempts += 1
        if guess == secret:
            print(f"Correct in {attempts} attempts!")
            return attempts
        print("Too low." if guess < secret else "Too high.")


if __name__ == "__main__":
    play()
