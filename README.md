# Job Feed Starter

A small, dependency-free Python backend for cleaning and searching 325 fictional
job posts. It normalizes city names, removes duplicate listings, identifies
fresher-friendly roles, and serves search results as JSON over HTTP.

## Requirements

- Python 3.8 or newer
- `pytest` to run the test suite

The API itself uses only the Python standard library.

## Run the API

From the project root:

```powershell
python -m jobfeed.server
```

The server listens on `http://127.0.0.1:8000` by default. Search for fresher
roles in Pune with “analyst” in the title:

```text
http://127.0.0.1:8000/jobs?city=Pune&q=analyst
```

`GET /jobs` accepts these optional query parameters:

| Parameter | Description |
| --- | --- |
| `city` | Filter by city name (case-insensitive; known aliases are normalized). |
| `q` | Case-insensitive substring search in the job title. |

Results are JSON, filtered to fresher-friendly posts, and sorted newest first.
The server can be configured with `--host` and `--port`, for example:

```powershell
python -m jobfeed.server --host 0.0.0.0 --port 8080
```

## Run the tests

Install pytest if needed, then run the test suite from the project root:

```powershell
python -m pip install pytest
python -m pytest -q
```

## Project layout

```text
data/jobs.json       Fictional job-post data
jobfeed/feed.py      Feed cleaning, fresher filtering, and search
jobfeed/server.py    Standard-library HTTP API
tests/test_feed.py   Feed behavior tests
ISSUE.md             Original task issues
NOTES.md             Summary of changes
```

All job data in this project is fictional.
