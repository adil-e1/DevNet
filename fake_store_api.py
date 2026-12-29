import json

import requests


def apicall():
    parameters = {"limit": 1}
    response = requests.get(
        "https://fakestoreapi.com/products", params=parameters, timeout=10
    )
    response.raise_for_status()
    print(json.dumps(response.json(), indent=2))


if __name__ == "__main__":
    try:
        apicall()
    except requests.RequestException as error:
        raise SystemExit(f"Request failed: {error}")
