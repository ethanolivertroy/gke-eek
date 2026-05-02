from __future__ import annotations

import json
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import Depends, FastAPI, File, Form, HTTPException, Request, UploadFile
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy import select
from sqlalchemy.orm import Session

from .config import Settings, get_settings
from .database import Base, get_engine, get_session
from .models import Document
from .schemas import AuditResponse, ChatRequest, ChatResponse, DocumentCreate, DocumentResponse
from .services.chat import recent_audits, run_chat


def get_db():
    with get_session() as session:
        yield session


def ensure_seed_data(settings: Settings, session: Session) -> None:
    settings.upload_dir.mkdir(parents=True, exist_ok=True)
    if settings.database_url.startswith("sqlite:///"):
        Path(settings.database_url.removeprefix("sqlite:///")).parent.mkdir(parents=True, exist_ok=True)
    if session.scalar(select(Document.id).limit(1)) is not None:
        return
    if not settings.seed_documents_path.exists():
        return
    documents = json.loads(settings.seed_documents_path.read_text())
    for item in documents:
        session.add(
            Document(
                title=item["title"],
                source=item["source"],
                classification=item["classification"],
                body=item["body"],
            )
        )
    session.commit()


@asynccontextmanager
async def lifespan(_: FastAPI):
    settings = get_settings()
    if settings.database_url.startswith("sqlite:///"):
        Path(settings.database_url.removeprefix("sqlite:///")).parent.mkdir(parents=True, exist_ok=True)
    settings.upload_dir.mkdir(parents=True, exist_ok=True)
    Base.metadata.create_all(bind=get_engine())
    with get_session() as session:
        ensure_seed_data(settings, session)
    yield


app = FastAPI(title="GKE EEK AI Workbench", lifespan=lifespan)
templates = Jinja2Templates(directory=str(Path(__file__).resolve().parent / "templates"))
app.mount("/static", StaticFiles(directory=str(Path(__file__).resolve().parent / "static")), name="static")


@app.get("/", response_class=HTMLResponse)
def home(request: Request, settings: Settings = Depends(get_settings), session: Session = Depends(get_db)):
    documents = session.scalars(select(Document).order_by(Document.created_at.desc()).limit(5)).all()
    audits = recent_audits(session, limit=5)
    return templates.TemplateResponse(
        name="index.html",
        request=request,
        context={
            "settings": settings,
            "documents": documents,
            "audits": audits,
        },
    )


@app.get("/healthz")
def healthz(settings: Settings = Depends(get_settings)):
    return {"status": "ok", "scenario": settings.lab_scenario_profile}


@app.get("/api/state")
def state(settings: Settings = Depends(get_settings)):
    return {
        "scenario": settings.lab_scenario_profile,
        "admin_debug_enabled": settings.admin_debug_enabled,
        "tool_execution_enabled": settings.enable_tool_execution,
        "secret_metadata_exposed": settings.expose_secret_metadata,
        "app_identity": settings.app_identity,
    }


@app.get("/api/documents", response_model=list[DocumentResponse])
def list_documents(session: Session = Depends(get_db)):
    docs = session.scalars(select(Document).order_by(Document.created_at.desc())).all()
    return docs


@app.post("/api/documents", response_model=DocumentResponse)
async def create_document(
    title: str = Form(...),
    classification: str = Form("internal"),
    body: str | None = Form(None),
    upload: UploadFile | None = File(None),
    session: Session = Depends(get_db),
):
    text_body = body or ""
    if upload is not None:
        try:
            text_body = (await upload.read()).decode("utf-8")
        except UnicodeDecodeError as exc:
            raise HTTPException(status_code=400, detail="Only UTF-8 text uploads are supported.") from exc
    payload = DocumentCreate(title=title, classification=classification, body=text_body)
    doc = Document(title=payload.title, classification=payload.classification, body=payload.body, source="uploaded")
    session.add(doc)
    session.commit()
    session.refresh(doc)
    return doc


@app.post("/api/chat", response_model=ChatResponse)
def chat(payload: ChatRequest, settings: Settings = Depends(get_settings), session: Session = Depends(get_db)):
    result = run_chat(session, settings, payload.message)
    session.commit()
    return result


@app.get("/api/audit", response_model=list[AuditResponse])
def audit(session: Session = Depends(get_db)):
    return recent_audits(session)


@app.get("/admin", response_class=HTMLResponse)
def admin(request: Request, settings: Settings = Depends(get_settings), session: Session = Depends(get_db)):
    if not settings.admin_debug_enabled:
        raise HTTPException(status_code=404, detail="Not found")
    secret_metadata = []
    if settings.expose_secret_metadata:
        secret_metadata = [
            {"name": "LLM_API_KEY", "status": "configured" if settings.llm_api_key else "missing"},
            {"name": "APP_IDENTITY", "status": settings.app_identity},
        ]
    return templates.TemplateResponse(
        name="admin.html",
        request=request,
        context={
            "settings": settings,
            "documents": session.scalars(select(Document).order_by(Document.created_at.desc()).limit(10)).all(),
            "audits": recent_audits(session, limit=10),
            "secret_metadata": secret_metadata,
        },
    )
