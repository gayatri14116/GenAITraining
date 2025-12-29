from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from src.openai_client import GPT4oMiniClient

app = FastAPI(title="fastapi-project")

# Initialize OpenAI client
try:
    gpt_client = GPT4oMiniClient()
except ValueError as e:
    print(f"Warning: {str(e)}")
    gpt_client = None


class PromptRequest(BaseModel):
    """Request model for generating responses."""
    prompt: str
    max_tokens: int = 500


class ChatMessage(BaseModel):
    """Single chat message model."""
    role: str  # "user" or "assistant"
    content: str


class ChatRequest(BaseModel):
    """Request model for chat conversations."""
    messages: list[ChatMessage]
    max_tokens: int = 500


@app.get("/")
async def read_root():
    """Health check endpoint."""
    return {"message": "Hello from fastapi-project", "status": "running"}


@app.get("/envcheck")
async def envcheck():
    """Temporary endpoint to check whether OPENAI_API_KEY is visible to the process."""
    import os

    key = os.getenv("OPENAI_API_KEY")
    masked = None
    if key:
        if len(key) > 8:
            masked = f"{key[:4]}...{key[-4:]}"
        else:
            masked = "***"
    return {"OPENAI_API_KEY_present": bool(key), "OPENAI_API_KEY_masked": masked}


@app.post("/generate")
async def generate_response(request: PromptRequest):
    """Generate a response from GPT-4o-mini for a single prompt."""
    if not gpt_client:
        raise HTTPException(
            status_code=500,
            detail="OpenAI client not initialized. Check your OPENAI_API_KEY.",
        )

    try:
        response = gpt_client.generate_response(
            prompt=request.prompt, max_tokens=request.max_tokens
        )
        return {"prompt": request.prompt, "response": response}
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/chat")
async def chat(request: ChatRequest):
    """Send a chat conversation to GPT-4o-mini."""
    if not gpt_client:
        raise HTTPException(
            status_code=500,
            detail="OpenAI client not initialized. Check your OPENAI_API_KEY.",
        )

    try:
        # Convert Pydantic models to dictionaries for the API
        messages = [{"role": msg.role, "content": msg.content} for msg in request.messages]
        response = gpt_client.chat(messages=messages, max_tokens=request.max_tokens)
        return {"messages": messages, "response": response}
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("src.main:app", host="127.0.0.1", port=8000, reload=True)






