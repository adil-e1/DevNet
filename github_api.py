import json
import os

import requests


def list_repos():
    token = os.getenv("GITHUB_TOKEN")
    if not token:
        raise SystemExit("Set the GITHUB_TOKEN environment variable first.")

    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(
        "https://api.github.com/user/repos", headers=headers, timeout=10
    )
    response.raise_for_status()
    print(json.dumps(response.json(), indent=2))


if __name__ == "__main__":
    try:
        list_repos()
    except requests.RequestException as error:
        raise SystemExit(f"Request failed: {error}")
