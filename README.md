# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans and searches `data/jobs.json` (325 fictional posts).

Start the HTTP API from the repository root:

```bash
python -m jobfeed.api
```

Then request `http://127.0.0.1:8000/jobs?city=Pune&q=analyst`. Results are JSON, sorted newest first. Fresher jobs are returned by default; add `fresher_only=false` to include all experience levels.

Run the tests: `pip install pytest && pytest -q`.

## Frontend

The mobile-first fresher feed is in `index.html` and loads its jobs from the canonical `data/jobs.json`. The static site is published on Netlify: [View the live site](https://jobsfeedstarter.netlify.app/). To preview it locally, run `python -m http.server 8080` from the repository root and open `http://127.0.0.1:8080`.

The GitHub Pages workflow publishes the site when changes are pushed to `main` (or when manually started from the Actions tab). It assembles a temporary publish folder from `index.html` and `data/jobs.json`; the repository keeps only the canonical JSON file.
