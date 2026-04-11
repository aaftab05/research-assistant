from duckduckgo_search import DDGS
from config import settings
import logging

logger = logging.getLogger(__name__)

def ddg_search(query: str, max_results: int = None) -> list[dict]:
    """
    Search DuckDuckGo and return a list of results.
    Each result: {title, url, snippet}
    """
    max_results = max_results or settings.MAX_SEARCH_RESULTS
    results = []
    try:
        with DDGS() as ddgs:
            for r in ddgs.text(query, max_results=max_results):
                results.append({
                    "title": r.get("title", ""),
                    "url": r.get("href", ""),
                    "snippet": r.get("body", ""),
                    "source_type": "web",
                })
    except Exception as e:
        logger.error(f"DuckDuckGo search failed for '{query}': {e}")
    return results