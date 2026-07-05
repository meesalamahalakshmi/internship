# utils.py

import os
from theme import success, error, warning, info, title, menu


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def title_screen():

    clear()

    print(title("=" * 75))
    print(title("""
████████╗ █████╗ ███████╗██╗  ██╗    ███╗   ███╗ █████╗ ███████╗████████╗███████╗██████╗
╚══██╔══╝██╔══██╗██╔════╝██║ ██╔╝    ████╗ ████║██╔══██╗██╔════╝╚══██╔══╝██╔════╝██╔══██╗
   ██║   ███████║███████╗█████╔╝     ██╔████╔██║███████║███████╗   ██║   █████╗  ██████╔╝
   ██║   ██╔══██║╚════██║██╔═██╗     ██║╚██╔╝██║██╔══██║╚════██║   ██║   ██╔══╝  ██╔══██╗
   ██║   ██║  ██║███████║██║  ██╗    ██║ ╚═╝ ██║██║  ██║███████║   ██║   ███████╗██║  ██║
   ╚═╝   ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝    ╚═╝     ╚═╝╚═╝  ╚═╝╚══════╝   ╚═╝   ╚══════╝╚═╝  ╚═╝
"""))
    print(title("                     TASK MASTER PRO v5.0"))
    print(title("          Advanced File-Based Task Management System"))
    print(title("          Cognifyz Technologies Internship Project"))
    print(title("=" * 75))


def menu_screen():

    print(menu("""
======================== MAIN MENU ========================

1. Add New Task

2. View All Tasks

3. Update Task

4. Delete Task

5. Search Task

6. Sort Tasks

7. Task Report

8. About Project

9. Exit

===========================================================
"""))


def about():

    print(info("=" * 70))
    print(info("                  ABOUT PROJECT"))
    print(info("=" * 70))

    print("""
Project Name :

Task Master Pro v5.0

Developer :

Meesala Mahalakshmi

Internship :

Cognifyz Technologies

Language :

Python

Concepts Used :

✔ Object Oriented Programming
✔ File Handling
✔ CRUD Operations
✔ Exception Handling
✔ Search & Sort
✔ Reports
✔ Backup
✔ Logging
✔ Validation
✔ Modular Programming
""")

    print(info("=" * 70))


def goodbye():

    print(success("=" * 70))
    print(success("""
Thank You For Using

████████╗ █████╗ ███████╗██╗  ██╗
╚══██╔══╝██╔══██╗██╔════╝██║ ██╔╝
   ██║   ███████║███████╗█████╔╝
   ██║   ██╔══██║╚════██║██╔═██╗
   ██║   ██║  ██║███████║██║  ██╗
   ╚═╝   ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝

TASK MASTER PRO v5.0
"""))

    print(success("Developed By : Meesala Mahalakshmi"))
    print(success("Submitted To : Cognifyz Technologies"))
    print(success("Python Development Internship"))
    print(success("=" * 70))


def success_msg(message):
    print(success("\n✔ " + message))


def error_msg(message):
    print(error("\n✖ " + message))


def warning_msg(message):
    print(warning("\n⚠ " + message))


def info_msg(message):
    print(info("\nℹ " + message))