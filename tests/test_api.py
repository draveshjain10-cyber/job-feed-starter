from app import app
from jobfeed.feed import load, search

def test_jobs_endpoint_filters_and_sorts():
    r = app.test_client().get("/jobs?city=Pune&q=analyst")
    assert r.status_code == 200
    data = r.get_json()
    assert data["count"] == len(data["jobs"]) > 0
    assert all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in data["jobs"])
    dates = [j["posted_on"] for j in data["jobs"]]
    assert dates == sorted(dates, reverse=True)

def test_search_defaults_and_fresher_flag():
    jobs = load("data/jobs.json")
    assert len(search(jobs, fresher_only=False)) > len(search(jobs))