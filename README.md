# Lead Inbox

A Python script that fetches user data from a public API, extracts key fields
(name, email, city, latitude), and saves them to a CSV file. It's the first
building block of a lead-capture system that will become a FastAPI service.

## How to run

```bash
python -m venv .venv
source .venv/bin/activate
pip install requests
python fetch_users.py
```

Output: `users.csv` in the project folder.

## Error handling

- **Timeout:** gives up after 10 seconds instead of hanging
- **No internet / server down:** prints a clear error and exits with code 1
- **HTTP errors (404, 500):** caught via `raise_for_status()`, reported cleanly
- **Invalid JSON:** caught and reported
- **Missing fields in a record:** that record is skipped; the rest still save

## Roadmap

- [x] Fetch, parse, and save API data with error handling
- [ ] Refactor into reusable functions with config in `.env`
- [ ] Store leads in a database (SQL)
- [ ] FastAPI endpoints: `POST /leads`, `GET /leads`
- [ ] AI auto-reply to new leads
