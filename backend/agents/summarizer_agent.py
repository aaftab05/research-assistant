import google.generativeai as genai
from config import settings
import logging
import json
import re

logger = logging.getLogger(__name__)

genai.configure(api_key=settings.GEMINI_API_KEY)

class SummarizerAgent:
    """
    Simulated agent: uses Gemini to summarize collected sources.
    """
    name = "SummarizerAgent"

    def __init__(self):
        self.model = genai.GenerativeModel(settings.GEMINI_MODEL)

    def run(self, topic: str, sources: list[dict]) -> tuple[str, list[str], dict]:
        """
        Returns (summary, key_points, agent_step).
        """
        if not sources:
            return "No information found for this topic.", [], {
                "agent": self.name,
                "action": "Attempted summarization",
                "result": "Skipped — no sources available.",
            }

        # Build context from sources
        context_parts = []
        for i, src in enumerate(sources, 1):
            context_parts.append(
                f"[Source {i} — {src['source_type'].upper()}]\n"
                f"Title: {src['title']}\n"
                f"URL: {src['url']}\n"
                f"Content: {src['snippet'][:800]}\n"
            )
        context = "\n---\n".join(context_parts)

        prompt = f"""You are an expert research assistant. Using the sources below, write a comprehensive research summary on the topic: "{topic}".

SOURCES:
{context}

Respond ONLY with valid JSON in this exact format (no markdown, no extra text):
{{
  "summary": "A thorough 3-5 paragraph summary of the topic based on the sources.",
  "key_points": [
    "Key point 1",
    "Key point 2",
    "Key point 3",
    "Key point 4",
    "Key point 5"
  ]
}}
"""
        try:
            response = self.model.generate_content(prompt)
            raw = response.text.strip()
            # Strip markdown fences if present
            raw = re.sub(r"^```json\s*|^```\s*|```$", "", raw, flags=re.MULTILINE).strip()
            data = json.loads(raw)
            summary = data.get("summary", "")
            key_points = data.get("key_points", [])
            tokens = response.usage_metadata.total_token_count

            step = {
                "agent": self.name,
                "action": f"Generated summary using Gemini ({settings.GEMINI_MODEL})",
                "result": f"Produced summary ({len(summary)} chars) with {len(key_points)} key points.",
                "tokens": tokens,
            }
            return summary, key_points, step

        except Exception as e:
            logger.error(f"Gemini summarization failed: {e}")
            fallback = f"Research on '{topic}' gathered {len(sources)} sources but summarization encountered an error: {e}"
            step = {
                "agent": self.name,
                "action": "Summarization via Gemini",
                "result": f"Error: {str(e)}",
                "tokens": 0,
            }
            return fallback, [], step