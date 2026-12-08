# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans and searches `data/jobs.json` (325 fictional posts).

Start the HTTP API from the repository root:

```bash
python -m jobfeed.api
```

Then request `http://127.0.0.1:8000/jobs?city=Pune&q=analyst`. Results are JSON, sorted newest first. Fresher jobs are returned by default; add `fresher_only=false` to include all experience levels.

Run the tests: `pip install pytest && pytest -q`.
