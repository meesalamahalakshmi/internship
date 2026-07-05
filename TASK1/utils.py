# utils.py

def line():
    """Print a separator line"""
    print("=" * 60)


def welcome():
    """Display welcome message"""

    line()
    print(" WELCOME TO LOST TEMPLE ADVENTURE ")
    line()

    print("You are a brave explorer.")
    print("Your mission is to find the Lost Temple Treasure.")
    print("Make wise decisions to survive!")

    line()


def instructions():
    """Display game rules"""

    print("\n GAME INSTRUCTIONS")
    line()

    print("1. You start with 3 lives.")
    print("2. Every correct decision gives you points.")
    print("3. Wrong decisions reduce one life.")
    print("4. Collect useful items during your journey.")
    print("5. Find the treasure to win the game.")

    line()


def game_over():
    """Display game over message"""

    print("\n GAME OVER!")
    print("You lost all your lives.")
    print("Better luck next time!")

    line()


def victory():
    """Display winning message"""

    print("\n CONGRATULATIONS!")
    print("You discovered the Lost Temple Treasure!")
    print("You completed the adventure successfully!")

    line()


def invalid_choice():
    """Display invalid choice message"""

    print("\n Invalid choice!")
    print("Please enter a valid option.")


def thank_you():
    """Display exit message"""

    print("\nThank you for playing Lost Temple Adventure!")
    print("Have a great day!")

    line()