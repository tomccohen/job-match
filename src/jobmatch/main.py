from fastapi import FastAPI

app = FastAPI(
    title="job-match",
    description="Ranks open tech roles against a job seeker's skill profile.",
    version="0.1.0",
)


@app.get("/health")
def health() -> dict[str, str]:
    """Liveness check: returns 200 if the app process is up and serving requests."""
    return {"status": "ok"}
