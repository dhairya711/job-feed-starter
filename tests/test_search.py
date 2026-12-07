from jobfeed.feed import load, search

JOBS = load("data/jobs.json")

def test_sorted_newest_first():
    dates = [j["posted_on"] for j in search(JOBS)]
    assert dates == sorted(dates, reverse=True)

def test_city_filter_is_case_and_alias_insensitive():
    assert len(search(JOBS, city="bangalore")) == len(search(JOBS, city="Bengaluru")) > 0

def test_role_filter():
    assert all("analyst" in j["title"].lower() for j in search(JOBS, role_contains="ANALYST"))

def test_no_duplicates():
    keys = [(j["company"].lower(), j["title"].lower(), j["city"]) for j in search(JOBS)]
    assert len(keys) == len(set(keys))
