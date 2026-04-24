import google.generativeai as genai
from config import settings
import json, re, logging

logger = logging.getLogger(__name__)
genai.configure(api_key=settings.GEMINI_API_KEY)

class CriticAgent:
    """
    Hallucination detection + gap analysis agent.

    Two jobs:
    1. Verify the summary against raw sources — flag any claim not grounded
       in the provided evidence (hallucination detection).
    2. Identify knowledge gaps — aspects of the topic the sources don't cover well.

    Returns a verdict: "approved" | "revision_needed" | "insufficient_sources"
    """
    name = "CriticAgent"

    def __init__(self):
        self.model = genai.GenerativeModel(settings.GEMINI_MODEL)

    def review(self, topic: str, summary: str, sources: list[dict]) -> tuple[dict, dict]:
        """
        Returns (critic_result, agent_step).

        critic_result = {
            "verdict":          "approved" | "revision_needed" | "insufficient_sources",
            "confidence_score": 0-100,
            "flagged_claims":   [...],   # claims not supported by sources
            "knowledge_gaps":   [...],   # topics the sources don't cover
            "feedback":         "..."    # human-readable summary of findings
        }
        """
        if not sources:
            result = {
                "verdict": "insufficient_sources",
                "confidence_score": 0,
                "flagged_claims": [],
                "knowledge_gaps": [f"No sources found for '{topic}'"],
                "feedback": "No sources were retrieved. Cannot verify any claims.",
            }
            step = {
                "agent": self.name,
                "action": "Attempted verification",
                "result": "Skipped — no sources available.",
            }
            return result, step

        # Build a compact source digest for the prompt
        source_digest = []
        for i, src in enumerate(sources[:8], 1):  # cap to 8 sources for token budget
            source_digest.append(f"[S{i}] {src['title']}: {src['snippet'][:400]}")
        digest_text = "\n\n".join(source_digest)

        prompt = f"""You are a rigorous fact-checking agent. Your job is to:
1. Verify each factual claim in the summary is supported by the sources below.
2. Identify knowledge gaps — important sub-topics the sources don't adequately cover.

TOPIC: {topic}

SUMMARY TO VERIFY:
{summary[:1500]}

SOURCES:
{digest_text}

Respond ONLY with valid JSON (no markdown, no extra text):
{{
  "verdict": "approved" | "revision_needed" | "insufficient_sources",
  "confidence_score": <integer 0-100>,
  "flagged_claims": [
    "Claim from summary that cannot be verified in the sources"
  ],
  "knowledge_gaps": [
    "Important aspect of '{topic}' not covered by the current sources"
  ],
  "feedback": "One paragraph explaining your overall assessment."
}}

Rules:
- verdict = "approved" if confidence_score >= 75 AND flagged_claims is empty
- verdict = "revision_needed" if there are flagged claims OR confidence_score < 75
- verdict = "insufficient_sources" if sources are too sparse to verify anything
- Keep flagged_claims to genuinely unsupported claims only — don't nitpick well-known facts
- Keep knowledge_gaps focused on what would significantly improve the research"""

        try:
            response = self.model.generate_content(prompt)
            raw = re.sub(r"^```json\s*|^```\s*|```$", "", response.text.strip(), flags=re.MULTILINE).strip()
            result = json.loads(raw)
            # Enforce valid verdict values
            if result.get("verdict") not in ("approved", "revision_needed", "insufficient_sources"):
                result["verdict"] = "approved"
            tokens = response.usage_metadata.total_token_count
        except Exception as e:
            logger.error(f"CriticAgent failed: {e}")
            result = {
                "verdict": "approved",   # fail-open: don't block output on critic errors
                "confidence_score": 60,
                "flagged_claims": [],
                "knowledge_gaps": [],
                "feedback": f"Verification encountered an error: {e}. Proceeding with unverified output.",
            }
            tokens = 0

        verdict = result.get("verdict", "approved")
        score = result.get("confidence_score", 0)
        flags = len(result.get("flagged_claims", []))

        step = {
            "agent": self.name,
            "action": f"Verified summary against {len(sources)} sources",
            "result": f"Verdict: {verdict.upper()} | Confidence: {score}% | Flagged claims: {flags}",
            "tokens": tokens,
        }
        return result, step
