# utils.py

import os


# ==========================================================
# Clear Screen
# ==========================================================

def clear():

    os.system("cls" if os.name == "nt" else "clear")


# ==========================================================
# Title
# ==========================================================

def title():

    clear()

    print("=" * 75)

    print(r"""
 ██████╗ ██╗████████╗██╗  ██╗██╗   ██╗██████╗
██╔════╝ ██║╚══██╔══╝██║  ██║██║   ██║██╔══██╗
██║  ███╗██║   ██║   ███████║██║   ██║██████╔╝
██║   ██║██║   ██║   ██╔══██║██║   ██║██╔══██╗
╚██████╔╝██║   ██║   ██║  ██║╚██████╔╝██████╔╝
 ╚═════╝ ╚═╝   ╚═╝   ╚═╝  ╚═╝ ╚═════╝ ╚═════╝
""")

    print("               GITHUB EXPLORER PRO v1.0")
    print("      Interactive GitHub Repository Explorer")
    print("      Cognifyz Technologies Internship Project")

    print("=" * 75)


# ==========================================================
# Menu
# ==========================================================

def menu():

    print("\nMAIN MENU\n")

    print("1. Search Repository")
    print("2. Top Python Repositories")
    print("3. Top AI Repositories")
    print("4. Top Web Development Repositories")
    print("5. Save Results")
    print("6. Generate Report")
    print("7. About Project")
    print("8. Exit")

    print("=" * 75)


# ==========================================================
# About
# ==========================================================

def about():

    print("\n" + "=" * 75)

    print("ABOUT PROJECT")

    print("=" * 75)

    print("""
Project Name :

GitHub Explorer Pro

Version :

1.0

Developed By :

Meesala Mahalakshmi

Description :

Interactive GitHub Repository Explorer

Technologies :

• Python
• Requests
• GitHub API
• JSON
• File Handling
• Modular Programming

Purpose :

Search GitHub repositories
View repository information
Generate reports
Save search results

Submitted For :

Cognifyz Technologies Internship
""")

    print("=" * 75)


# ==========================================================
# Success
# ==========================================================

def success(message):

    print("\n✓", message)


# ==========================================================
# Error
# ==========================================================

def error(message):

    print("\n✗", message)


# ==========================================================
# Info
# ==========================================================

def info(message):

    print("\n→", message)


# ==========================================================
# Goodbye
# ==========================================================

def goodbye():

    print("\n" + "=" * 75)

    print("""
Thank You For Using

 ██████╗ ██╗████████╗██╗  ██╗██╗   ██╗██████╗
██╔════╝ ██║╚══██╔══╝██║  ██║██║   ██║██╔══██╗
██║  ███╗██║   ██║   ███████║██║   ██║██████╔╝
██║   ██║██║   ██║   ██╔══██║██║   ██║██╔══██╗
╚██████╔╝██║   ██║   ██║  ██║╚██████╔╝██████╔╝
 ╚═════╝ ╚═╝   ╚═╝   ╚═╝  ╚═╝ ╚═════╝ ╚═════╝

GitHub Explorer Pro

Developed By

Meesala Mahalakshmi

Submitted For

Cognifyz Technologies Internship
""")

    print("=" * 75)