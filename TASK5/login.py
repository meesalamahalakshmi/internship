# login.py

import getpass
import time


USERNAME = "admin"
PASSWORD = "admin123"


def login():

    print("=" * 65)
    print("                 TASK MASTER PRO LOGIN")
    print("=" * 65)

    attempts = 3

    while attempts > 0:

        username = input("\nUsername : ")
        password = getpass.getpass("Password : ")

        if username == USERNAME and password == PASSWORD:

            print("\nLogin Successful!")
            print("Welcome,", username)

            time.sleep(1)

            return True

        else:

            attempts -= 1

            print("\nInvalid Username or Password!")

            print("Attempts Left :", attempts)

    print("\nAccess Denied!")

    return False