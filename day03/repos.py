import requests
import sys
import json
import os
from dotenv import load_dotenv

load_dotenv()
token = os.getenv("GITHUB_TOKEN")

user_name = sys.argv[1]

def get_stars(repo):
    return repo["stargazers_count"]

def get():
    r = requests.get(
        f"https://api.github.com/users/{user_name}/repos",
        params={"per_page": 100},
        headers={"Authorization": f"Bearer {token}"},
        timeout=10
    )
    repos = r.json()
    sorted_repos = sorted(repos, key=get_stars, reverse=True)
    print(len(sorted_repos))
    print(r.headers["X-RateLimit-Limit"], r.headers["X-RateLimit-Remaining"])
    result = []
    for repo in sorted_repos[:5]:
        result.append({"名字": repo["name"], "星星数": repo["stargazers_count"], "语言": repo["language"]})
    with open("repos.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)

get()
