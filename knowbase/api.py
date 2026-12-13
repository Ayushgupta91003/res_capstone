"""FastAPI entry point and request contract."""
from contextlib import asynccontextmanager
import os
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field, field_validator

from .rag import build_knowledge_base

ROOT = Path(__file__).resolve().parents[1]


class Question(BaseModel):
    question: str = Field(min_length=3, max_length=1000)
    session_id: str | None = Field(default=None, max_length=80, pattern=r"^[\w-]+$")
    format: Literal["md", "txt", "pdf", "html"] | None = None

    @field_validator("question")
    @classmethod
    def strip_question(cls, value: str) -> str:
        if len(value.strip()) < 3:
            raise ValueError("Enter at least three characters")
        return value.strip()


def create_app(knowledge_base=None) -> FastAPI:
    @asynccontextmanager
    async def lifespan(app):
        folder = Path(os.environ.get("KNOWBASE_CORPUS", ROOT / "corpus"))
        app.state.kb = knowledge_base if knowledge_base is not None else build_knowledge_base(folder)
        yield

    app = FastAPI(title="KnowBase", lifespan=lifespan)

    @app.get("/", include_in_schema=False)
    def home():
        return FileResponse(ROOT / "knowbase" / "index.html")

    @app.get("/health")
    def health():
        return {"status": "ready"}

    @app.post("/ask")
    def ask(body: Question, request: Request):
        return request.app.state.kb.ask(body.question, body.session_id, body.format)

    @app.post("/reindex")
    def reindex(request: Request):
        try:
            return request.app.state.kb.reindex()
        except Exception as error:
            raise HTTPException(422, "Refresh failed. Check corpus files and server log.") from error

    return app


app = create_app()
