"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip()
    return CITY_ALIASES.get(c.casefold(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return int(nums[0]) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove repeated posts, ignoring text case and URL tracking parameters."""
    seen, out = set(), []
    for j in jobs:
        url = j.get("url", "").strip()
        if url:
            parts = urlsplit(url)
            query = [(name, value) for name, value in parse_qsl(parts.query, keep_blank_values=True)
                     if not name.casefold().startswith("utm_")]
            canonical_url = urlunsplit((parts.scheme.casefold(), parts.netloc.casefold(),
                                        parts.path.rstrip("/"), urlencode(query), ""))
            k = ("url", canonical_url)
        else:
            k = ("details", *(str(j.get(field, "")).strip().casefold()
                               for field in ("company", "title", "city")))
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter job posts by city and title, then sort newest posts first."""
    city_filter = normalize_city(city).casefold() if city else None
    role_filter = role_contains.strip().casefold() if role_contains else None
    results = []
    for job in dedupe(jobs):
        job_city = normalize_city(job.get("city", ""))
        if city_filter and job_city.casefold() != city_filter:
            continue
        if role_filter and role_filter not in str(job.get("title", "")).casefold():
            continue
        if fresher_only and not is_fresher(job):
            continue
        results.append(dict(job, city=job_city))
    return sorted(results, key=lambda job: job.get("posted_on", ""), reverse=True)
