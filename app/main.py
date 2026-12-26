"""RescueLedger API skeleton.

Zero-payment guardrail: only Builder promo credits; never add a card.
Token Factory is OpenAI-compatible: https://api.tokenfactory.nebius.com/v1/
"""
import hashlib, os
from fastapi import FastAPI, UploadFile
from pydantic import BaseModel

app = FastAPI(title="RescueLedger")

class Evidence(BaseModel):
    location: str
    damage_type: str
    severity: int  # 0..3
    confidence: float
    sources: list[str] = []
    approved: bool = False

@app.get("/health")
def health():
    return {"ok": True, "nebius_key_set": bool(os.getenv("NEBIUS_API_KEY"))}

@app.post("/triage")
async def triage(file: UploadFile, location: str):
    data = await file.read()
    job_id = hashlib.sha256(data).hexdigest()[:16]  # idempotent key for spot retries
    # TODO: Nemotron 3.5 VL via Token Factory -> structured Evidence
    # TODO: Tavily official-source verification with citations
    # TODO: checkpoint job state so preemptible VM SIGTERM can resume
    return {"job_id": job_id, "location": location, "status": "queued"}

@app.post("/approve")
def approve(ev: Evidence):
    # TODO: only after human approval, write via Composio (Sheets/GitHub/Gmail)
    return {"approved": ev.approved, "written": False}
