from pathlib import Path
from flask import Flask, jsonify, request
from jobfeed.feed import load, search

app = Flask(__name__)
JOBS = load(str(Path(__file__).parent / "data" / "jobs.json"))

@app.get("/")
def home():
    return jsonify(message="Job feed API. Try /jobs?city=Pune&q=analyst")

@app.get("/jobs")
def jobs():
    city = request.args.get("city")
    q = request.args.get("q")
    fresher_only = request.args.get("fresher_only", "true").lower() != "false"
    results = search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
    return jsonify(count=len(results), jobs=results)

if __name__ == "__main__":
    app.run(debug=True)