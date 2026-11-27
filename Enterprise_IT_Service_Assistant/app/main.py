from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .agent import run_agent

app = FastAPI()

STATIC_DIR = (
    Path(__file__).resolve().parent.parent
    / "static"
)


class ChatRequest(BaseModel):
    message: str
    history: list = []


@app.get("/")
def home():
    return FileResponse(
        STATIC_DIR / "index.html"
    )


@app.get("/health")
def health():
    return {
        "status": "ok"
    }


@app.post("/api/chat")
def chat_endpoint(
    request: ChatRequest
):
    return run_agent(
        request.message,
        request.history
    )


app.mount(
    "/static",
    StaticFiles(directory=STATIC_DIR),
    name="static"
)