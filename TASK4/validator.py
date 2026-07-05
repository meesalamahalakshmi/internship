# validator.py

def get_temperature():

    while True:

        try:

            temp = float(input("Enter Temperature : "))

            return temp

        except ValueError:

            print("Please enter a valid number.")