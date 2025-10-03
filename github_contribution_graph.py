# github_contribution_graph.py
import requests

def fetch_github_events(user):
    url = f"https://api.github.com/users/{user}/events"
    r = requests.get(url)
    if r.status_code == 200:
        for event in r.json()[:5]:
            print(event["type"], "on", event["repo"]["name"])
    else:
        print("Error fetching data")

fetch_github_events("octocat")
