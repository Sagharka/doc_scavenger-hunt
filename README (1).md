# Documentation Scavenger Hunt

Module 4 - REST API Fundamentals

## Written Answers

**1. What endpoint do you use to search repositories?**

The endpoint is `GET /search/repositories` (full URL: `https://api.github.com/search/repositories`).

**2. What query parameters can you use to sort the results by stars?**

Pass `sort=stars` together with `order=desc` to get the most-starred first (`order=asc` reverses it). Keep in mind that `q` is mandatory and `order` does nothing unless `sort` is set.

**3. What is the rate limit for unauthenticated search requests?**

The cap for unauthenticated search calls is 10 requests per minute (30 per minute once you authenticate).

**4. What Accept header does GitHub recommend?**

The value to send is `Accept: application/vnd.github+json`, GitHub's own JSON media type. The docs also pair it with an `X-GitHub-Api-Version` header. The newest version is `2026-03-10`, and if you leave the header out, GitHub falls back to `2022-11-28`.

## Python Script

[`doc_scavenger.py`](doc_scavenger.py) fetches the 3 most-starred repositories in the `google` organization with the search endpoint (`q=org:google`, `sort=stars`, `order=desc`, `per_page=3`). It prints each repo's name, description, star count and primary language, then prints the remaining rate limit.

### How to run

```bash
pip install requests
python doc_scavenger.py
```
