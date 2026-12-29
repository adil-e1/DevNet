# DevNet

Small Python scripts for practising REST API calls.

| Script | What it does |
|---|---|
| `fake_store_api.py` | Gets one product from fakestoreapi.com |
| `github_api.py` | Lists your GitHub repositories (needs a token) |
| `postman_api.py` | Tests basic auth against postman-echo.com |

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python fake_store_api.py
python postman_api.py
```

`github_api.py` reads a GitHub personal access token from `GITHUB_TOKEN`.
This prompts for it, so it stays out of your shell history:

```bash
read -rs GITHUB_TOKEN && export GITHUB_TOKEN
python github_api.py
```

Never commit your token.
