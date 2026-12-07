# job-feed-starter

Python fresher job feed and Flask search API over `data/jobs.json` (325 fictional posts).

## Setup and tests
```bash
pip install -r requirements.txt
pytest -q
```

## Run the API
```bash
flask --app app run
```
Example query:
`GET http://127.0.0.1:5000/jobs?city=Pune&q=analyst` (supports `city`, `q`, and `fresher=true|false`).
