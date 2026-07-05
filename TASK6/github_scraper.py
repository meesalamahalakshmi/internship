# github_scraper.py

import requests


def search_repositories(keyword):

    url = "https://api.github.com/search/repositories"

    params = {
        "q": keyword,
        "sort": "stars",
        "order": "desc",
        "per_page": 10
    }

    try:

        response = requests.get(url, params=params)

        response.raise_for_status()

        data = response.json()

        return data["items"]

    except Exception as e:

        print("\nUnable to Fetch Data.")

        print(e)

        return []