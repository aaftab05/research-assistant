from pydantic import BaseModel
from typing import Optional

class ResearchRequest(BaseModel):
    topic: str
    depth: Optional[str] = "standard"   # "quick" | "standard" | "deep"

class Source(BaseModel):
    title: str
    url: str
    snippet: str
    source_type: str    # "web" | "wikipedia"

class AgentStep(BaseModel):
    agent: str
    action: str
    result: str

class ResearchResponse(BaseModel):
    session_id: int
    topic: str
    summary: str
    key_points: list[str]
    sources: list[Source]
    agent_log: list[AgentStep]
    created_at: str

class SessionSummary(BaseModel):
    id: int
    topic: str
    summary: str
    created_at: str

class DeleteResponse(BaseModel):
    success: bool
    message: str