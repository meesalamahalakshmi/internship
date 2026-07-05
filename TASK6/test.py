from github_scraper import search_repositories

repos = search_repositories("python")

print(len(repos))