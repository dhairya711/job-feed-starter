from flask import Flask, request, jsonify
from jobfeed.feed import load, search

app = Flask(__name__)
JOBS = load()

@app.get("/jobs")
def jobs():
    """Return filtered fresher/all job postings as JSON sorted newest first."""
    fresher = request.args.get("fresher", "true").lower() != "false"
    return jsonify(search(
        JOBS,
        city=request.args.get("city"),
        role_contains=request.args.get("q"),
        fresher_only=fresher,
    ))
