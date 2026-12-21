# job-match

Pulls open roles from tech companies' public job boards and ranks them against a job
seeker's skill profile, explaining **what's missing** for each role.

> **Status:** early development (Milestone 0: project setup). Screenshots and a live demo
> will be added once the MVP is complete.

## Why

Looking for a tech job means reading dozens of job descriptions, one by one, to answer two
questions: *"Which of these roles fit me best?"* and *"What am I missing for the ones I want?"*
For students and juniors this is especially hard: every posting lists a different mix of
technologies, and it's not clear which gaps matter most.

job-match answers both questions automatically. It collects open roles straight from
companies' own job boards, extracts the skills each role asks for, ranks the roles against
your skills, and shows exactly what's missing for each one.

## Features (MVP)

1. **Job ingestion**: fetches open roles from public ATS job-board APIs
   (Greenhouse, Lever, Comeet) on a schedule. No scraping.
2. **Normalized job model**: one `Job` schema across all sources, stored in PostgreSQL.
3. **Skill extraction**: finds skills in job text using a skills dictionary with synonyms
   (e.g. `JS` → `JavaScript`).
4. **User profiles**: an API for creating a profile with a list of skills.
5. **Match scoring**: ranks jobs for a profile and lists the missing skills per job.
6. **Free-text search**: TF-IDF search over job titles and descriptions.
7. **Production basics**: Docker, GitHub Actions CI, and a simple web demo page (ranked
   matches with missing skills, plus search) deployed as a live demo.

## How it works

```
 ATS APIs ──► ingestion ──► normalize ──► PostgreSQL ◄── API (FastAPI)
(Greenhouse,   (per-source    (Job model)      │             │
 Lever,         clients)                       ▼             ▼
 Comeet)                               skill extraction   profiles, ranked
                                       TF-IDF index       matches, search
```

## Tech stack

Python 3.12 · FastAPI · PostgreSQL · pytest · ruff · uv · Docker · GitHub Actions

## Project structure

```
src/jobmatch/
├── main.py            # FastAPI app
├── db/                # models and database session
├── ingestion/
│   └── sources/       # one client per ATS (Greenhouse, Lever, Comeet)
├── skills/            # skill extraction + skills dictionary
├── matching/          # match score + missing skills
├── search/            # TF-IDF search
└── api/routes/        # HTTP endpoints
tests/
├── unit/              # fast tests, no DB or network
└── integration/       # tests against a real database
data/                  # target companies and their ATS board tokens
docs/                  # supporting docs (e.g. company/source list)
```

## Getting started

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync                                   # install dependencies
uv run uvicorn jobmatch.main:app --reload # run the API on http://localhost:8000
uv run pytest                             # run tests
uv run ruff check . && uv run ruff format --check .   # lint
```

Interactive API docs are served at `http://localhost:8000/docs`.

## Data sources and terms of use

job-match only uses **public, documented job-board APIs** that companies expose so their
openings can be listed elsewhere. It does not scrape LinkedIn or any other site. Per-source
terms of use and the list of target companies are documented in
[`docs/companies.md`](docs/companies.md).

## Roadmap

**MVP:** the seven features above, in that order.

**v2 (later):** advice for closing skill gaps, practice tasks, project recommendations,
React Native client.
