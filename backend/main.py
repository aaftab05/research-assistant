from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import logging

from config import settings
from database import init_db, save_session, get_all_sessions, get_session, delete_session
from agents.orchestrator import OrchestratorAgent
from models.schemas import (
    ResearchRequest, ResearchResponse,
    SessionSummary, DeleteResponse, Source, AgentStep
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    logger.info("Database initialized.")
    yield

app = FastAPI(
    title="Research Assistant API",
    description="Multi-agent research assistant powered by Gemini + Wikipedia + DuckDuckGo",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

orchestrator = OrchestratorAgent()


# ── Routes ────────────────────────────────────────────────────────────────────

@app.get("/health")
async def health():
    return {"status": "ok", "model": settings.GEMINI_MODEL}


@app.post("/api/research", response_model=ResearchResponse)
async def research(req: ResearchRequest):
    """
    Main endpoint. Runs the full multi-agent pipeline:
    SearchAgent → WikiAgent → SummarizerAgent (Gemini)
    """
    topic = req.topic.strip()
    if not topic:
        raise HTTPException(status_code=400, detail="Topic cannot be empty.")
    if len(topic) > 300:
        raise HTTPException(status_code=400, detail="Topic too long (max 300 chars).")

    logger.info(f"Researching topic: '{topic}' depth={req.depth}")

    result = orchestrator.run(topic, depth=req.depth)

    session_id = await save_session(
        topic=result["topic"],
        summary=result["summary"],
        sources=result["sources"],
        agent_log=result["agent_log"],
    )

    return ResearchResponse(
        session_id=session_id,
        topic=result["topic"],
        summary=result["summary"],
        key_points=result["key_points"],
        sources=[Source(**s) for s in result["sources"]],
        agent_log=[AgentStep(**step) for step in result["agent_log"]],
        created_at=result["created_at"],
    )


@app.get("/api/sessions", response_model=list[SessionSummary])
async def list_sessions():
    """Return all past research sessions (newest first)."""
    sessions = await get_all_sessions()
    return [
        SessionSummary(
            id=s["id"],
            topic=s["topic"],
            summary=s["summary"][:200] + "..." if s["summary"] and len(s["summary"]) > 200 else s["summary"],
            created_at=s["created_at"],
        )
        for s in sessions
    ]


@app.get("/api/sessions/{session_id}", response_model=ResearchResponse)
async def get_research_session(session_id: int):
    """Retrieve a full research session by ID."""
    session = await get_session(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found.")
    return ResearchResponse(
        session_id=session["id"],
        topic=session["topic"],
        summary=session["summary"],
        key_points=[],  # Not stored separately — extract from summary if needed
        sources=[Source(**s) for s in session["sources"]],
        agent_log=[AgentStep(**step) for step in session["agent_log"]],
        created_at=session["created_at"],
    )


@app.delete("/api/sessions/{session_id}", response_model=DeleteResponse)
async def delete_research_session(session_id: int):
    """Delete a research session."""
    success = await delete_session(session_id)
    if not success:
        raise HTTPException(status_code=404, detail="Session not found.")
    return DeleteResponse(success=True, message=f"Session {session_id} deleted.")
