# Shaadi.dev — Wedding Planner Starter

An original educational full-stack app for Week 2 of the AI Engineering Bootcamp.
This is the **application that the AI Scrum Master will explore**, not the agent.
It is not affiliated with any commercial wedding platform.

## Quick start (macOS / Linux)

```bash
cd shaadi-dev
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

Windows: create the venv with `py -3.12 -m venv .venv` and activate with
`.venv\Scripts\activate` before installing dependencies.

Open http://127.0.0.1:8000 for the dashboard and http://127.0.0.1:8000/docs
for interactive API documentation. Seed data is automatically created on startup
in `data/wedding.db`. No API key or LLM is needed to run the app.

## What works

- Guest management, RSVP status tracking, vendor management, budget items,
  seating assignments and event scheduling.
- Add, list, edit and delete records in each module from the browser or via API.
- SQLite persistence, validation, foreign keys, one RSVP and seat per guest.
- Dashboard totals and recorded planned events.
- Seating is limited to guests who have accepted, with eight seats per table.
- Sample fictional records; no external messaging service or personal information.

## Repository layers

```
app/main.py     # FastAPI entry point, routing and static files
app/routers/   # API endpoints
app/schemas/   # request validation
app/services/  # business rules
app/repositories/ # database access
app/db/        # schema, connection and fictional seed data
frontend/     # HTML, CSS and JavaScript
tests/        # isolated API acceptance tests
```

Follow a request: router → service → repository → database.
Frontend requests use the same API.

## Run tests

```bash
python -m unittest discover -s tests -v
```
