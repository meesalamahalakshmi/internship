# patterns.py


def left_triangle(rows):

    pattern = ""

    print("\nLEFT TRIANGLE\n")

    for i in range(1, rows + 1):

        line = ""

        for j in range(1, i + 1):
            line += str(j)

        print(line)

        pattern += line + "\n"

    return pattern


def right_triangle(rows):

    pattern = ""

    print("\nRIGHT TRIANGLE\n")

    for i in range(1, rows + 1):

        line = " " * (rows - i)

        for j in range(1, i + 1):
            line += str(j)

        print(line)

        pattern += line + "\n"

    return pattern


def pyramid(rows):

    pattern = ""

    print("\nNUMBER PYRAMID\n")

    for i in range(1, rows + 1):

        line = " " * (rows - i)

        for j in range(1, i + 1):
            line += str(j)

        for j in range(i - 1, 0, -1):
            line += str(j)

        print(line)

        pattern += line + "\n"

    return pattern


def reverse_triangle(rows):

    pattern = ""

    print("\nREVERSE TRIANGLE\n")

    for i in range(rows, 0, -1):

        line = ""

        for j in range(1, i + 1):
            line += str(j)

        print(line)

        pattern += line + "\n"

    return pattern


def floyd(rows):

    pattern = ""

    print("\nFLOYD'S TRIANGLE\n")

    number = 1

    for i in range(1, rows + 1):

        line = ""

        for j in range(i):

            line += str(number) + " "

            number += 1

        print(line)

        pattern += line + "\n"

    return pattern


def diamond(rows):

    pattern = ""

    print("\nDIAMOND PATTERN\n")

    for i in range(1, rows + 1):

        line = " " * (rows - i)

        for j in range(1, i + 1):
            line += str(j)

        for j in range(i - 1, 0, -1):
            line += str(j)

        print(line)

        pattern += line + "\n"

    for i in range(rows - 1, 0, -1):

        line = " " * (rows - i)

        for j in range(1, i + 1):
            line += str(j)

        for j in range(i - 1, 0, -1):
            line += str(j)

        print(line)

        pattern += line + "\n"

    return pattern