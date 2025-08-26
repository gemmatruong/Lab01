""" LAB #01
    08/25/2025

    Student 1: Thi, Truong
    Student 2: Udonna, Uchegbulam

    A Guessing Game that generates a random number between 1 and 100 and prompts the user to guess the number.
"""

import check_input
import random

def main():
    """Main function to run the guessing game."""

    # Initialize variables
    num_of_guess = 0
    target_number = random.randint(1, 100)

    print("- Guessing Game -")

    user_guess = check_input.get_int_range("I’m thinking of a number. Make a guess (1-100): ", 1, 100)

    # Loop until the user guesses the correct number
    while True:

        num_of_guess += 1

        # Check the user's guess and prompt accordingly
        if user_guess < target_number:
            print("Too low!", end = "  ")
        elif user_guess > target_number:
            print("Too high!", end = "  ")
        else:
            print(f"Correct! You got it in {num_of_guess} tries.")
            break

        user_guess = check_input.get_int_range("Guess again (1-100): ", 1, 100)


if __name__ == '__main__':
    main()