# utils.py
import time


def loading():

    print("\nGenerating Pattern", end="")

    for _ in range(3):
        time.sleep(0.5)
        print(".", end="", flush=True)

    print("\n")


def statistics(pattern_name, rows):

    line()

    print("PATTERN STATISTICS\n")

    print(f"Pattern Name : {pattern_name}")
    print(f"Rows         : {rows}")
    print(f"Status       : Generated Successfully")

    line()

def line():
    print("=" * 70)


def title():

    line()

    print("""
██████╗  █████╗ ████████╗████████╗███████╗██████╗ ███╗   ██╗
██╔══██╗██╔══██╗╚══██╔══╝╚══██╔══╝██╔════╝██╔══██╗████╗  ██║
██████╔╝███████║   ██║      ██║   █████╗  ██████╔╝██╔██╗ ██║
██╔═══╝ ██╔══██║   ██║      ██║   ██╔══╝  ██╔══██╗██║╚██╗██║
██║     ██║  ██║   ██║      ██║   ███████╗██║  ██║██║ ╚████║
╚═╝     ╚═╝  ╚═╝   ╚═╝      ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝  ╚═══╝
""")

    print("                PATTERN STUDIO PRO")
    print("      Cognifyz Technologies Internship Project")
    print("      Generate Beautiful Number Patterns")

    line()


def menu():

    print("\nMAIN MENU\n")

    print("1. Left Triangle")
    print("2. Right Triangle")
    print("3. Number Pyramid")
    print("4. Reverse Triangle")
    print("5. Floyd's Triangle")
    print("6. Diamond Pattern")
    print("7. About Project")
    print("8. Exit")

    line()


def about():

    line()

    print("PROJECT INFORMATION\n")

    print("Project Name : Pattern Studio Pro")

    print("Language     : Python")

    print("Concepts Used:")

    print("✓ Loops")
    print("✓ Nested Loops")
    print("✓ Functions")
    print("✓ User Input")
    print("✓ Modular Programming")

    print("\nDeveloper : Meesala Mahalakshmi")

    line()


def success():

    print("\nPattern Generated Successfully!")

    line()
    


def invalid():

    print("\nInvalid Choice!")

    print("Please enter a valid option.")

    line()


def goodbye():

    line()

    print("""
Thank You For Using

██████╗  █████╗ ████████╗████████╗███████╗██████╗
██╔══██╗██╔══██╗╚══██╔══╝╚══██╔══╝██╔════╝██╔══██╗
██████╔╝███████║   ██║      ██║   █████╗  ██████╔╝
██╔═══╝ ██╔══██║   ██║      ██║   ██╔══╝  ██╔══██╗
██║     ██║  ██║   ██║      ██║   ███████╗██║  ██║
╚═╝     ╚═╝  ╚═╝   ╚═╝      ╚═╝   ╚══════╝╚═╝  ╚═╝

Pattern Studio Pro

Developed By

Meesala Mahalakshmi

Submitted For

Cognifyz Technologies Internship
""")

    line()