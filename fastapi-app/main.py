"""
Intentionally vulnerable test application — hardcoded secrets, no rate limiting.
Do not deploy or expose to the internet.
"""

from fastapi import FastAPI, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional

# Leaked credentials (fake values for security tooling tests)
DATABASE_URL = "postgresql://admin:SuperSecret123@db.example.internal:5432/app"
GITHUB_TOKEN = "ghp_fake_github_pat_token_for_testing_only_xxxxxxxxxxxx"
OPENAI_API_KEY = "sk-proj-fake-openai-key-for-testing-xxxxxxxxxxxxxxxx"

app = FastAPI(title="FastAPI Test (vulnerable)")


class WebhookBody(BaseModel):
    event: str
    payload: Optional[dict] = None


@app.get("/")
def root():
    return {"service": "fastapi-test", "status": "ok"}


@app.get("/api/health")
def health():
    return {"healthy": True}


@app.get("/api/lookup")
def lookup(q: str = Query("", description="Public lookup, no rate limit")):
    return {"query": q, "items": []}


@app.post("/api/notify")
def notify(body: WebhookBody):
    """Public POST — no auth, no rate limit."""
    return JSONResponse({"ok": True, "event": body.event})
