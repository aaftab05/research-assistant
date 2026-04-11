import wikipediaapi
from config import settings
import logging

logger = logging.getLogger(__name__)

_wiki = wikipediaapi.Wikipedia(
    language="en",
    user_agent="ResearchAssistant/1.0 (educational project)"
)

def wiki_search(topic: str) -> dict | None:
    """
    Fetch a Wikipedia page summary for the given topic.
    Returns {title, url, snippet, source_type} or None.
    """
    try:
        page = _wiki.page(topic)
        if not page.exists():
            # Try a slight variation — strip extra words
            short = topic.split()[0] if " " in topic else topic
            page = _wiki.page(short)
        if page.exists():
            text = page.summary[: settings.MAX_WIKI_CHARS]
            return {
                "title": page.title,
                "url": page.fullurl,
                "snippet": text,
                "source_type": "wikipedia",
            }
    except Exception as e:
        logger.error(f"Wikipedia fetch failed for '{topic}': {e}")
    return None