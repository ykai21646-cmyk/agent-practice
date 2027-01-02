from fastapi import FastAPI
from pydantic import BaseModel
from agent import run_agent

class ChatRequest(BaseModel):
    session_id: str
    message: str

app = FastAPI()

sessions = {}

@app.post("/chat")
def chat(request: ChatRequest):
    session_id = request.session_id

    if session_id not in sessions:
        sessions[session_id] = []

    answer, ok, tools_used = run_agent(request.message, sessions[session_id])
    
    response = {
        "session_id": request.session_id,
        "reply": answer,
        "ok": ok,
        "tools_used": tools_used
    }
    return response