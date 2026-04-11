from tools.wikipedia_tool import wiki_search

class WikiAgent:
    """
    Simulated agent: fetches a Wikipedia article for the topic.
    """
    name = "WikiAgent"

    def run(self, topic: str) -> tuple[list[dict], dict]:
        """
        Returns (sources, agent_step).
        """
        result = wiki_search(topic)
        sources = [result] if result else []

        step = {
            "agent": self.name,
            "action": f"Fetched Wikipedia article for: '{topic}'",
            "result": f"Found Wikipedia page: '{result['title']}'" if result else "No Wikipedia page found.",
        }
        return sources, step