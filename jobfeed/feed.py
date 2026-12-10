"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip()
    return CITY_ALIASES.get(c.lower(), c.title())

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

def _key(job):
    return (
        job["company"].strip().lower(),
        job["title"].strip().lower(),
        normalize_city(job["city"]).lower(),
    )

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city, ignoring case)."""
    seen, out = set(), []
    for j in jobs:
        k = _key(j)
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Clean the jobs, filter them, and return them newest first."""
    if fresher_only:
        results = fresher_feed(jobs)
    else:
        results = [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)]
    if city and city.strip():
        wanted = normalize_city(city).lower()
        results = [j for j in results if j["city"].lower() == wanted]
    if role_contains and role_contains.strip():
        q = role_contains.strip().lower()
        results = [j for j in results if q in j["title"].lower()]
    # newest first; ties broken by id so the order is stable
    results.sort(key=lambda j: j["id"])
    results.sort(key=lambda j: j["posted_on"], reverse=True)
    return results