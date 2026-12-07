# Notes
What broke:
1. normalize_city checked CITY_ALIASES with raw input instead of c.lower(), so "Bangalore" missed.
2. min_years used nums[-1] instead of nums[0], so "0-2 yrs" and "1-3 years" gave 2 and 3 and got dropped.
3. dedupe used case-sensitive keys without normalize_city, so "DATA ANALYST" / "pune" and "bangalore" / "Bengaluru" stayed separate (URLs are not in the key).
What I changed:
Added conftest.py, fixed the 3 bugs in jobfeed/feed.py, added search(), tests/test_search.py, and GET /jobs in app.py with requirements.txt.
What I threw away / limits:
Skipped stripping utm params from URLs because dedupe ignores URLs. When duplicates differ on experience, dedupe keeps the first one. Tested locally (7 passed, /jobs?city=Pune&q=analyst works); not deployed yet.
