import uuid

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from orchestrator import orchestrator


app = FastAPI(title="Retail Multi-Agent API")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str
    session_id: str | None = None


class ChatResponse(BaseModel):
    session_id: str
    reply: str


@app.get("/")
def home():
    return {
        "message": "Retail Multi-Agent API is running."
    }


@app.post("/api/chat", response_model=ChatResponse)
def chat(req: ChatRequest):

    if not req.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty."
        )

    session_id = req.session_id or str(uuid.uuid4())

    reply = orchestrator.handle(
        session_id=session_id,
        message=req.message
    )

    return ChatResponse(
        session_id=session_id,
        reply=reply
    )