import google.generativeai as genai
from config import settings
import logging, re

logger = logging.getLogger(__name__)
genai.configure(api_key=settings.GEMINI_API_KEY)

class AcademicAgent:
    """
    Reformats the research summary into an academic-style report
    with in-text citations and an APA reference list.
    """
    name = "AcademicAgent"

    def __init__(self):
        self.model = genai.GenerativeModel(settings.GEMINI_MODEL)

    def format(self, topic: str, summary: str, sources: list[dict]) -> tuple[str, dict]:
        """Returns (formatted_text, agent_step)."""
        source_list = "\n".join(
            f"[{i+1}] {s['title']} — {s['url']}"
            for i, s in enumerate(sources)
        )
        prompt = f"""You are an academic writing assistant. Rewrite the following research summary on "{topic}" as a structured academic report.

Requirements:
- Add in-text citations like (Author, Year) or [1] referencing the numbered sources below
- Include a proper APA-style References section at the end
- Use formal academic tone
- Structure: Abstract (2-3 sentences) → Introduction → Main Body (2-3 paragraphs) → Conclusion → References

SUMMARY:
{summary}

SOURCES:
{source_list}

Write the full academic report now:"""

        try:
            response = self.model.generate_content(prompt)
            formatted = response.text.strip()
            tokens = response.usage_metadata.total_token_count
        except Exception as e:
            logger.error(f"AcademicAgent failed: {e}")
            formatted = summary
            tokens = 0

        step = {
            "agent": self.name,
            "action": f"Reformatted as academic report with APA citations",
            "result": f"Generated {len(formatted)} char academic report for '{topic}'",
            "tokens": tokens,
        }
        return formatted, step
