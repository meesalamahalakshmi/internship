# login.py

import getpass
import time


USERNAME = "admin"
PASSWORD = "github123"


def login():

    print("=" * 65)
    print("              GITHUB EXPLORER PRO LOGIN")
    print("=" * 65)

    attempts = 3

    while attempts > 0:

        username = input("\nUsername : ")

        password = getpass.getpass("Password : ")

        if username == USERNAME and password == PASSWORD:

            print("\nLogin Successful!")

            return True

        attempts -= 1

        print(f"\nInvalid Username or Password!")
        print(f"Attempts Remaining : {attempts}")

    print("\nAccess Denied!")

    return False