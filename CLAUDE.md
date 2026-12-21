# CLAUDE.md

Guidance for AI coding assistants working in this repository.

## Project

job-match pulls open roles from tech companies' public ATS job-board APIs and ranks them
against a job seeker's skill profile, explaining what's missing for each role.
See [README.md](README.md) for the product overview.

**Stack:** Python 3.12, FastAPI, PostgreSQL, pytest, ruff, uv, Docker, GitHub Actions.

## Commands

```bash
uv sync                                    # install dependencies
uv run pytest                              # run tests
uv run ruff check . && uv run ruff format --check .   # lint + format check (CI runs both)
uv run uvicorn jobmatch.main:app --reload  # run the API locally
```

## Collaboration rules

This is a learning and portfolio project. The author must be able to explain every line.

- **Core logic is written by the author:** job parsing/normalization, skill extraction,
  match scoring and search. The assistant explains concepts, suggests an approach, and
  reviews the author's code. It does not write this code.
- **The assistant may write:** boilerplate, config, HTTP/networking plumbing, scripts,
  Docker, CI and docs.
- **Communication:** reply in Hebrew. Use English for technical terms, tool names and
  anything the author would say in an English interview. Briefly explain new terms.
- **Code, commits and docs:** English.

## Conventions

- Small, focused commits using Conventional Commits (`feat:`, `fix:`, `test:`, `docs:`,
  `ci:`, `chore:`).
- No AI attribution trailers (`Co-Authored-By`, session links) in commit messages.
- Push directly to `main`; no pull requests unless asked.
- Every core function has unit tests. Unit tests run offline, using recorded API
  responses in `tests/fixtures/`.
- Type hints on all functions.

## Data sources

Only public, documented job-board APIs: Greenhouse and Lever. No LinkedIn or other
scraping. Comeet is excluded by its API terms. Details and usage policy:
[docs/companies.md](docs/companies.md).

## Roadmap and status

MVP milestones, in order (one per session):

1. [ ] **Ingestion:** fetch jobs from Greenhouse and Lever into a common `RawJob`.
2. [ ] **Normalized Job model** in PostgreSQL, refreshed on a schedule.
3. [ ] **Skill extraction** with a skills dictionary and synonyms.
4. [ ] **User profile API** with skills.
5. [ ] **Match score** and ranked list with missing skills per job.
6. [ ] **Free-text search** (TF-IDF).
7. [ ] **Docker, CI, simple web demo page, README screenshots, live demo.**

v2 (not now): gap-closing advice, practice tasks, project recommendations, React Native app.

### Current status

- **Done:** Milestone 0 (setup): project structure, `/health` endpoint, CI, README, target
  companies, terms-of-use review.
- **In progress:** Milestone 1.
  - [x] Step 1: recorded fixtures (`tests/fixtures/`).
  - [ ] Step 2: the author designs the `RawJob` fields (field mapping for Greenhouse
    and Lever).
  - [ ] Steps 3–4: the author writes the Greenhouse and Lever parsers, with tests.
  - [ ] Step 5: HTTP client (fetching, timeouts, error handling).
  - [ ] Step 6: script that ingests all companies in `data/companies.yaml`.
- **Open items:** review Greenhouse's general Terms of Service.

Update this section at the end of every session.
