# main.py

from utils import *
from validator import get_rows
from patterns import *
from save_pattern import save_pattern


def save_option(pattern_name, rows, pattern):
    """Ask user whether to save the generated pattern."""

    success()

    choice = input("\nDo you want to save this pattern? (yes/no): ").lower()

    if choice == "yes":
        save_pattern(pattern_name, rows, pattern)
    else:
        print("\nPattern not saved.")


def main():

    while True:

        # ============================
        # TITLE
        # ============================

        title()

        # ============================
        # MENU
        # ============================

        menu()

        choice = input("Enter Your Choice (1-8): ")

        # ============================
        # LEFT TRIANGLE
        # ============================

        if choice == "1":

            rows = get_rows()

            pattern = left_triangle(rows)

            save_option("Left Triangle", rows, pattern)

        # ============================
        # RIGHT TRIANGLE
        # ============================

        elif choice == "2":

            rows = get_rows()

            pattern = right_triangle(rows)

            save_option("Right Triangle", rows, pattern)

        # ============================
        # NUMBER PYRAMID
        # ============================

        elif choice == "3":

            rows = get_rows()

            pattern = pyramid(rows)

            save_option("Number Pyramid", rows, pattern)

        # ============================
        # REVERSE TRIANGLE
        # ============================

        elif choice == "4":

            rows = get_rows()

            pattern = reverse_triangle(rows)

            save_option("Reverse Triangle", rows, pattern)

        # ============================
        # FLOYD'S TRIANGLE
        # ============================

        elif choice == "5":

            rows = get_rows()

            pattern = floyd(rows)

            save_option("Floyd's Triangle", rows, pattern)

        # ============================
        # DIAMOND PATTERN
        # ============================

        elif choice == "6":

            rows = get_rows()

            pattern = diamond(rows)

            save_option("Diamond Pattern", rows, pattern)

        # ============================
        # ABOUT PROJECT
        # ============================

        elif choice == "7":

            about()

        # ============================
        # EXIT
        # ============================

        elif choice == "8":

            goodbye()

            break

        # ============================
        # INVALID OPTION
        # ============================

        else:

            invalid()

        # ============================
        # CONTINUE?
        # ============================

        again = input("\nDo you want to generate another pattern? (yes/no): ").lower()

        if again != "yes":

            goodbye()

            break


if __name__ == "__main__":
    main()