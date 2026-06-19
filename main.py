from fastapi import FastAPI
from src.models import ChatMessage

app = FastAPI()

@app.get("/")
async def health_check():
    return {"status": "ok"}

@app.post(f"/chat")
async def chat(ChatMessage: ChatMessage):
    return {"message": ChatMessage.message}