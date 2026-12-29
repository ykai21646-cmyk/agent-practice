import requests
import os
from dotenv import load_dotenv
import sys

question = sys.argv[1]
load_dotenv()

api_key = os.getenv("TAVILY_API_KEY")

r = requests.post(
    "https://api.tavily.com/search",
    headers={"Authorization": f"Bearer {api_key}"},
    json={
        "query": question,
        "max_results": 5,
    },
    timeout=30
)
if r.status_code == 401:
    print("key无效")
elif r.status_code != 200:
    print(f"status_code is {r.status_code}" + ", " + r.text)
else:
    response = r.json()

    for item in response["results"]:
        print(item["url"])
        print(item["title"])