from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from src.groq_client import GroqClient

app = FastAPI(title="fastapi-groq-project")

# Initialize Groq client
try:
    groq_client = GroqClient()
except ValueError as e:
    print(f"Warning: {str(e)}")
    groq_client = None

class PromptRequest(BaseModel):
    prompt: str
    max_tokens: int = 500

from typing import Literal

class ChatMessage(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str

class ChatRequest(BaseModel):
    messages: list[ChatMessage]
    max_tokens: int = 500

@app.get("/")
async def read_root():
    return {"message": "Hello from fastapi-groq-project", "status": "running"}

@app.get("/envcheck")
async def envcheck():
    import os
    key = os.getenv("GROQ_API_KEY")
    masked = None
    if key:
        if len(key) > 8:
            masked = f"{key[:4]}...{key[-4:]}"
        else:
            masked = "***"
    return {"GROQ_API_KEY_present": bool(key), "GROQ_API_KEY_masked": masked}

@app.post("/generate")
async def generate_response(request: PromptRequest):
    if not groq_client:
        raise HTTPException(
            status_code=500,
            detail="Groq client not initialized. Check your GROQ_API_KEY.",
        )
    try:
        response = groq_client.generate_response(
            prompt=request.prompt, max_tokens=request.max_tokens
        )
        return {"prompt": request.prompt, "response": response}
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/chat")
async def chat(request: ChatRequest):
    if not groq_client:
        raise HTTPException(
            status_code=500,
            detail="Groq client not initialized. Check your GROQ_API_KEY.",
        )
    allowed_roles = {"system", "user", "assistant"}
    for msg in request.messages:
        if msg.role not in allowed_roles:
            raise HTTPException(
                status_code=400,
                detail=f"Invalid role '{msg.role}'. Allowed roles: {allowed_roles}"
            )
    try:
        messages = [{"role": msg.role, "content": msg.content} for msg in request.messages]
        response = groq_client.chat(messages=messages, max_tokens=request.max_tokens)
        return {"messages": messages, "response": response}
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.groq_main:app", host="127.0.0.1", port=8001, reload=True)
