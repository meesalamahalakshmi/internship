# report.py

import os
from datetime import datetime
from collections import Counter


def generate_report(repositories):

    if len(repositories) == 0:

        print("\nNo Repository Data Available!")
        return

    # Create reports folder
    os.makedirs("reports", exist_ok=True)

    filename = "reports/github_report.txt"

    total = len(repositories)

    total_stars = 0
    total_forks = 0

    languages = []

    highest = repositories[0]

    for repo in repositories:

        total_stars += repo["stargazers_count"]
        total_forks += repo["forks_count"]

        if repo["language"]:

            languages.append(repo["language"])

        if repo["stargazers_count"] > highest["stargazers_count"]:

            highest = repo

    average = total_stars / total

    if languages:

        popular = Counter(languages).most_common(1)[0][0]

    else:

        popular = "Unknown"

    with open(filename, "w", encoding="utf-8") as file:

        file.write("=" * 80 + "\n")
        file.write("           GITHUB EXPLORER PRO - ANALYTICS REPORT\n")
        file.write("=" * 80 + "\n\n")

        file.write("Generated On : {}\n\n".format(
            datetime.now().strftime("%d-%m-%Y %I:%M %p")
        ))

        file.write(f"Total Repositories : {total}\n")
        file.write(f"Total Stars        : {total_stars}\n")
        file.write(f"Total Forks        : {total_forks}\n")
        file.write(f"Average Stars      : {average:.2f}\n")
        file.write(f"Popular Language   : {popular}\n\n")

        file.write("=" * 80 + "\n")
        file.write("TOP REPOSITORY\n")
        file.write("=" * 80 + "\n\n")

        file.write(f"Repository : {highest['name']}\n")
        file.write(f"Owner      : {highest['owner']['login']}\n")
        file.write(f"Language   : {highest['language']}\n")
        file.write(f"Stars      : {highest['stargazers_count']}\n")
        file.write(f"Forks      : {highest['forks_count']}\n")
        file.write(f"Issues     : {highest['open_issues_count']}\n")
        file.write(f"URL        : {highest['html_url']}\n\n")

        file.write("=" * 80 + "\n")
        file.write("ALL REPOSITORIES\n")
        file.write("=" * 80 + "\n\n")

        for i, repo in enumerate(repositories, start=1):

            file.write(f"{i}. {repo['name']}\n")
            file.write(f"   Owner : {repo['owner']['login']}\n")
            file.write(f"   Language : {repo['language']}\n")
            file.write(f"   Stars : {repo['stargazers_count']}\n")
            file.write(f"   URL : {repo['html_url']}\n")
            file.write("-" * 80 + "\n")

    print("\n✓ Report Generated Successfully!")
    print("Saved Location :", os.path.abspath(filename))