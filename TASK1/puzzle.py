# puzzle.py

import random


def puzzle():

    print("\n" + "=" * 60)
    print("PUZZLE ROOM")
    print("=" * 60)

    print("Solve the puzzle to unlock the Secret Door.\n")

    num1 = random.randint(5, 20)
    num2 = random.randint(5, 20)

    correct_answer = num1 + num2

    while True:

        try:

            user_answer = int(input(f"What is {num1} + {num2}? : "))

            if user_answer == correct_answer:

                print("\nCorrect Answer!")
                print("The Secret Door Opens...")
                return True

            else:

                print("\nWrong Answer!")
                print("The Secret Door Remains Locked.")
                return False

        except ValueError:

            print("\nPlease enter numbers only!")