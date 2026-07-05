from game import start_game


def main():

    while True:

        start_game()

        print()

        again = input("Do you want to play again? (yes/no): ").lower()

        if again == "yes":

            print("\nRestarting Game...\n")

        elif again == "no":

            print("\nThank you for playing.")
            break

        else:

            print("\nInvalid Input.")
            break


if __name__ == "__main__":
    main()