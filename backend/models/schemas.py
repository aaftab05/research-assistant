from pydantic import BaseModel
from typing import Optional

class ResearchRequest(BaseModel):
    topic: str
    depth: Optional[str] = "standard"   # "quick" | "standard" | "deep"
    output_format: Optional[str] = "Standard" # "Standard" | "Academic" | "Blog" | "Briefing"

class Source(BaseModel):
    title: str
    url: str
    snippet: str
    source_type: str    # "web" | "wikipedia"

class AgentStep(BaseModel):
    agent: str
    action: str
    result: str
    tokens: Optional[int] = None

class CriticResult(BaseModel):
    verdict: str
    confidence_score: int
    flagged_claims: list[str]
    knowledge_gaps: list[str]
    feedback: str

class PerformanceMetrics(BaseModel):
    total_latency_seconds: float
    ram_usage_mb: float
    total_llm_api_calls: int
    total_tokens: int
    total_search_requests: int

class ResearchResponse(BaseModel):
    session_id: int
    topic: str
    summary: str
    key_points: list[str]
    sources: list[Source]
    agent_log: list[AgentStep]
    critic_result: Optional[CriticResult] = None
    metrics: Optional[PerformanceMetrics] = None
    iterations: int = 1
    output_format: str = "Standard"
    created_at: str

class SessionSummary(BaseModel):
    id: int
    topic: str
    summary: str
    metrics: Optional[PerformanceMetrics] = None
    iterations: int = 1
    output_format: str = "Standard"
    created_at: str

class DeleteResponse(BaseModel):
    success: bool
    message: str