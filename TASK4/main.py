# main.py

from converter import *
from validator import *
from utils import *


def main():

    while True:

        title()

        menu()

        choice = input("Enter Choice : ")

        if choice == "1":

            temp = get_temperature()

            result = celsius_to_fahrenheit(temp)

            print(f"\n{temp}°C = {result:.2f}°F")

        elif choice == "2":

            temp = get_temperature()

            result = fahrenheit_to_celsius(temp)

            print(f"\n{temp}°F = {result:.2f}°C")

        elif choice == "3":

            goodbye()

            break

        else:

            print("\nInvalid Choice!")

        again = input("\nDo another conversion? (yes/no): ").lower()

        if again != "yes":

            goodbye()

            break


if __name__ == "__main__":

    main()