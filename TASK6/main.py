# main.py
from secrets import choice

from login import login
from loading import loading
from github_scraper import search_repositories

from report import generate_report
from utils import *
from logger import log_activity
from validator import validate_menu,validate_keyword

repositories = []


def display_results(repos):

    if len(repos) == 0:

        error("No Repository Found!")
        return

    print("\n" + "=" * 75)
    print("SEARCH RESULTS")
    print("=" * 75)

    for i, repo in enumerate(repos, start=1):

        print(f"\nRepository #{i}")
        print("-" * 75)

        print(f"Name        : {repo['name']}")
        print(f"Owner       : {repo['owner']['login']}")
        print(f"Language    : {repo['language']}")
        print(f"Stars       : {repo['stargazers_count']}")
        print(f"Forks       : {repo['forks_count']}")
        print(f"Open Issues : {repo['open_issues_count']}")
        print(f"URL         : {repo['html_url']}")

        description = repo["description"]

        if description:
            print(f"Description : {description}")
        else:
            print("Description : Not Available")

        print("-" * 75)


def main():

    global repositories

    while True:

        title()
        menu()

        choice = input("Enter Your Choice (1-8): ")

        if not validate_menu(choice):

            error("Invalid Menu Choice!")

            input("\nPress Enter To Continue...")

            continue

        # =======================================
        # Search Repository
        # =======================================

        if choice == "1":

            keyword = input("\nEnter Repository Name : ")

            repositories = search_repositories(keyword)

            display_results(repositories)

        # =======================================
        # Top Python Projects
        # =======================================

        elif choice == "2":

            repositories = search_repositories("Python")

            display_results(repositories)

        # =======================================
        # Top AI Projects
        # =======================================

        elif choice == "3":

            repositories = search_repositories("Artificial Intelligence")

            display_results(repositories)

        # =======================================
        # Top Web Projects
        # =======================================

        elif choice == "4":

            repositories = search_repositories("Web Development")

            display_results(repositories)

        # =======================================
        # Save Results
        # =======================================

        elif choice == "5":

            if repositories:

                save_results(repositories)

            else:

                error("Search repositories first!")
        # =======================================
        # Report
        # =======================================

        elif choice == "6":

            if repositories:

                generate_report(repositories)

            else:

                error("Search repositories first!")

        # =======================================
        # About
        # =======================================

        elif choice == "7":

            about()

        # =======================================
        # Exit
        # =======================================

        elif choice == "8":

            goodbye()

            break

        else:

            error("Invalid Choice!")

        input("\nPress Enter To Continue...")


if __name__ == "__main__":

    try:

        main()

    except KeyboardInterrupt:

        print("\nProgram Closed!")

    except Exception as e:

        print("\nUnexpected Error!")
        print(e)