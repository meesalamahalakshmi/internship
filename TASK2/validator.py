# validator.py

def get_rows():

    while True:

        try:

            rows = int(input("\nEnter Number of Rows (1-20): "))

            if rows <= 0:

                print("Rows must be greater than zero.")

            elif rows > 20:

                print("Maximum allowed rows are 20.")

            else:

                return rows

        except ValueError:

            print("Please enter numbers only.")