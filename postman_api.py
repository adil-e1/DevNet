import json

import requests


def apicall():
    # Public demo credentials published by Postman, not a secret.
    response = requests.get(
        "https://postman-echo.com/basic-auth",
        auth=("postman", "password"),
        timeout=10,
    )
    response.raise_for_status()
    print(json.dumps(response.json(), indent=2))


if __name__ == "__main__":
    try:
        apicall()
    except requests.RequestException as error:
        raise SystemExit(f"Request failed: {error}")
