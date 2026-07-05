# loading.py

import time


def loading():

    print("\nLoading Task Master Pro", end="")

    for i in range(6):

        print(".", end="", flush=True)

        time.sleep(0.4)

    print("\n")