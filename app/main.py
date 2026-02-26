from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class DigestConfig(BaseModel):
    frequency: str  # daily, weekly
    recipient_email: str
    sources: List[str]  # openproject, github, slack

@app.post("/digest/configure")
def configure_digest(config: DigestConfig):
    return {
        "configured": True,
        "frequency": config.frequency,
        "recipient": config.recipient_email,
        "sources": config.sources
    }

@app.post("/digest/send")
def send_digest(email: str):
    # Simulate sending digest
    return {
        "sent": True,
        "recipient": email,
        "items": 5,
        "timestamp": "2026-02-25T10:00:00Z"
    }

@app.get("/digest/preview/{email}")
def preview_digest(email: str):
    return {
        "recipient": email,
        "summary": {
            "tasks_completed": 3,
            "tasks_assigned": 5,
            "meetings_today": 2
        },
        "content": "Sample digest content..."
    }