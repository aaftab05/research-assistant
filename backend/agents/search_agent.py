from tools.ddg_search import ddg_search

class SearchAgent:
    """
    Simulated agent: queries DuckDuckGo for web results.
    """
    name = "SearchAgent"

    def run(self, topic: str, depth: str = "standard") -> tuple[list[dict], dict]:
        """
        Returns (sources, agent_step).
        depth controls how many results to fetch.
        """
        max_results = {"quick": 3, "standard": 5, "deep": 8}.get(depth, 5)
        results = ddg_search(topic, max_results=max_results)

        step = {
            "agent": self.name,
            "action": f"Searched DuckDuckGo for: '{topic}' (depth={depth})",
            "result": f"Found {len(results)} web results.",
        }
        return results, step