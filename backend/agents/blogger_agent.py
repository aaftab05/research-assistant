import google.generativeai as genai
from config import settings
import logging

logger = logging.getLogger(__name__)
genai.configure(api_key=settings.GEMINI_API_KEY)

class BloggerAgent:
    """
    Transforms the research summary into an SEO-optimized blog post
    with a compelling headline, subheadings, and a CTA.
    """
    name = "BloggerAgent"

    def __init__(self):
        self.model = genai.GenerativeModel(settings.GEMINI_MODEL)

    def format(self, topic: str, summary: str, key_points: list[str]) -> tuple[str, dict]:
        """Returns (formatted_text, agent_step)."""
        kp_text = "\n".join(f"- {kp}" for kp in key_points)
        prompt = f"""You are an expert blog writer. Transform the research below on "{topic}" into an engaging, SEO-optimized blog post.

Requirements:
- Catchy H1 headline (include the keyword "{topic}")
- Meta description (160 chars max) at the very top, labelled "Meta:"
- Use H2 and H3 subheadings to break up sections
- Conversational but authoritative tone
- Include a "Key Takeaways" bullet section
- End with a "Final Thoughts" paragraph and a CTA (call-to-action)
- Aim for ~600-800 words

SUMMARY:
{summary}

KEY POINTS:
{kp_text}

Write the full blog post now:"""

        try:
            response = self.model.generate_content(prompt)
            formatted = response.text.strip()
            tokens = response.usage_metadata.total_token_count
        except Exception as e:
            logger.error(f"BloggerAgent failed: {e}")
            formatted = summary
            tokens = 0

        step = {
            "agent": self.name,
            "action": "Reformatted as SEO blog post",
            "result": f"Generated {len(formatted)} char blog post for '{topic}'",
            "tokens": tokens,
        }
        return formatted, step
