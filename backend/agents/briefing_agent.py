import google.generativeai as genai
from config import settings
import logging

logger = logging.getLogger(__name__)
genai.configure(api_key=settings.GEMINI_API_KEY)

class BriefingAgent:
    """
    Condenses the research into a tight executive briefing:
    situation, key facts, implications, recommended actions.
    """
    name = "BriefingAgent"

    def __init__(self):
        self.model = genai.GenerativeModel(settings.GEMINI_MODEL)

    def format(self, topic: str, summary: str, key_points: list[str]) -> tuple[str, dict]:
        """Returns (formatted_text, agent_step)."""
        kp_text = "\n".join(f"- {kp}" for kp in key_points)
        prompt = f"""You are a senior policy analyst. Condense the research below into a structured executive briefing on "{topic}".

Use EXACTLY this structure (keep each section tight — 2-4 bullet points or 1-2 sentences):

EXECUTIVE BRIEFING: {topic.upper()}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

SITUATION
• [What is happening / what is this topic]

KEY FACTS
• [Most important verified facts]

IMPLICATIONS
• [Why this matters — strategic, economic, societal]

KNOWLEDGE GAPS
• [What is still unclear or contested]

RECOMMENDED ACTIONS
• [What a decision-maker should do or watch]

SOURCES: {'{N}'} sources consulted

SUMMARY:
{summary}

KEY POINTS:
{kp_text}

Write the briefing now:"""

        try:
            response = self.model.generate_content(prompt)
            formatted = response.text.strip()
            tokens = response.usage_metadata.total_token_count
        except Exception as e:
            logger.error(f"BriefingAgent failed: {e}")
            formatted = summary
            tokens = 0

        step = {
            "agent": self.name,
            "action": "Reformatted as executive briefing",
            "result": f"Generated {len(formatted)} char briefing for '{topic}'",
            "tokens": tokens,
        }
        return formatted, step
