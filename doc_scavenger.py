"""
doc_scavenger.py

Uses the GitHub REST API search endpoint to fetch the 3 most-starred
repositories in the "google" organization, prints the details of each one,
then prints the remaining rate limit.

Docs: https://docs.github.com/en/rest/search/search#search-repositories
"""

from datetime import datetime

import requests

BASE_URL = "https://api.github.com"
SEARCH_ENDPOINT = "/search/repositories"

HEADERS = {
    "Accept": "application/vnd.github+json",  # media type GitHub recommends
    "X-GitHub-Api-Version": "2026-03-10",     # latest REST API version
    "User-Agent": "doc-scavenger-script",     # GitHub asks every request to send one
}

PARAMS = {
    "q": "org:google",  # only repositories owned by the google organization
    "sort": "stars",    # sort the results by star count
    "order": "desc",    # highest star count first
    "per_page": 3,      # return only the top 3
}


def fetch_top_repos():
    """Call the search endpoint and return the response object."""
    response = requests.get(
        BASE_URL + SEARCH_ENDPOINT,
        headers=HEADERS,
        params=PARAMS,
        timeout=10,
    )
    response.raise_for_status()  # turn 4xx/5xx responses into an exception
    return response


def print_repos(repos):
    """Print the name, description, star count and primary language of each repo."""
    print("Top 3 most-starred repositories in the 'google' organization:\n")
    for rank, repo in enumerate(repos, start=1):
        print(f"{rank}. {repo['name']}")
        print(f"   Description: {repo.get('description') or 'No description'}")
        print(f"   Stars:       {repo['stargazers_count']:,}")
        print(f"   Language:    {repo.get('language') or 'Not specified'}")
        print()


def print_rate_limit(response):
    """Print the rate limit info that GitHub sends back in the response headers."""
    remaining = response.headers.get("X-RateLimit-Remaining")
    limit = response.headers.get("X-RateLimit-Limit")
    reset = response.headers.get("X-RateLimit-Reset")

    if remaining is None:
        print("Rate limit information was not included in the response.")
        return

    print(f"Rate limit remaining: {remaining} of {limit} requests")
    if reset:
        reset_time = datetime.fromtimestamp(int(reset)).strftime("%H:%M:%S")
        print(f"Rate limit resets at: {reset_time}")


def main():
    try:
        response = fetch_top_repos()
    except requests.exceptions.HTTPError as err:
        print(f"GitHub returned an error: {err}")
        if err.response is not None and err.response.status_code in (403, 429):
            print("You have probably hit the rate limit. Wait a minute and try again.")
        return
    except requests.exceptions.RequestException as err:
        print(f"The request failed: {err}")
        return

    repos = response.json().get("items", [])
    print_repos(repos)
    print_rate_limit(response)


if __name__ == "__main__":
    main()
