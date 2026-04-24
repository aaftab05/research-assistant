import google.generativeai as genai
from config import settings
import json, re, logging

logger = logging.getLogger(__name__)
genai.configure(api_key=settings.GEMINI_API_KEY)

class PlannerAgent:
    """
    Agentic planning layer.
    Given a topic (and optionally a gap analysis), it produces a list of
    specific search sub-queries that will maximally cover the topic.
    On re-plan calls it focuses only on the identified knowledge gaps.
    """
    name = "PlannerAgent"

    def __init__(self):
        self.model = genai.GenerativeModel(settings.GEMINI_MODEL)

    def plan(self, topic: str, gaps: list[str] | None = None) -> tuple[list[str], dict]:
        """
        Returns (sub_queries, agent_step).
        gaps: list of knowledge gaps identified by CriticAgent on a prior iteration.
        """
        if gaps:
            prompt = f"""You are a research planner. The initial research on "{topic}" is INCOMPLETE.

The following knowledge gaps were identified:
{chr(10).join(f'- {g}' for g in gaps)}

Generate 3-5 highly specific DuckDuckGo search queries that will fill ONLY these gaps.
Respond ONLY with valid JSON — no markdown, no extra text:
{{"queries": ["query 1", "query 2", "query 3"]}}"""
        else:
            prompt = f"""You are a research planner. Break the topic "{topic}" into 3-5 specific search sub-queries.
Each query should target a different angle: definition, recent news, technical detail, criticism/controversy, use cases.
Respond ONLY with valid JSON — no markdown, no extra text:
{{"queries": ["query 1", "query 2", "query 3"]}}"""

        try:
            response = self.model.generate_content(prompt)
            raw = re.sub(r"^```json\s*|^```\s*|```$", "", response.text.strip(), flags=re.MULTILINE).strip()
            data = json.loads(raw)
            queries = data.get("queries", [topic])
            tokens = response.usage_metadata.total_token_count
        except Exception as e:
            logger.warning(f"PlannerAgent fallback: {e}")
            queries = [topic]
            tokens = 0

        mode = "gap-filling re-plan" if gaps else "initial plan"
        step = {
            "agent": self.name,
            "action": f"Generated {len(queries)} sub-queries ({mode}) for: '{topic}'",
            "result": " | ".join(queries),
            "tokens": tokens,
        }
        return queries, step
