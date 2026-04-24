from duckduckgo_search import DDGS
from config import settings
import logging
import time

logger = logging.getLogger(__name__)

def ddg_search(query: str, max_results: int = None, retries: int = 2) -> list[dict]:
    """
    Search DuckDuckGo and return a list of results.
    Each result: {title, url, snippet}
    """
    max_results = max_results or settings.MAX_SEARCH_RESULTS
    results = []
    
    for attempt in range(retries):
        try:
            with DDGS() as ddgs:
                # Use backend='html' if lxml is available to avoid API limits.
                for r in ddgs.text(query, max_results=max_results, backend="html"):
                    results.append({
                        "title": r.get("title", ""),
                        "url": r.get("href", ""),
                        "snippet": r.get("body", ""),
                        "source_type": "web",
                    })
            if results:
                break
        except Exception as e:
            logger.warning(f"DuckDuckGo search failed for '{query}' (attempt {attempt + 1}/{retries}): {e}")
            if attempt < retries - 1:
                time.sleep(2)  # Wait before retry
    
    return results