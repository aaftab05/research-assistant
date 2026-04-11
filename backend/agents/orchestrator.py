from agents.search_agent import SearchAgent
from agents.wiki_agent import WikiAgent
from agents.summarizer_agent import SummarizerAgent
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class OrchestratorAgent:
    """
    Master agent that coordinates SearchAgent → WikiAgent → SummarizerAgent.
    Simulates a multi-agent pipeline.
    """
    name = "OrchestratorAgent"

    def __init__(self):
        self.search_agent = SearchAgent()
        self.wiki_agent = WikiAgent()
        self.summarizer_agent = SummarizerAgent()

    def run(self, topic: str, depth: str = "standard") -> dict:
        agent_log = []
        all_sources = []

        # Step 0: Orchestrator plans the pipeline
        agent_log.append({
            "agent": self.name,
            "action": f"Starting research pipeline for: '{topic}' (depth={depth})",
            "result": "Dispatching SearchAgent and WikiAgent in parallel simulation.",
        })

        # Step 1: Web search
        web_sources, search_step = self.search_agent.run(topic, depth)
        agent_log.append(search_step)
        all_sources.extend(web_sources)

        # Step 2: Wikipedia
        wiki_sources, wiki_step = self.wiki_agent.run(topic)
        agent_log.append(wiki_step)
        all_sources.extend(wiki_sources)

        # Step 3: Deduplication
        seen_urls = set()
        unique_sources = []
        for src in all_sources:
            if src["url"] not in seen_urls:
                seen_urls.add(src["url"])
                unique_sources.append(src)

        agent_log.append({
            "agent": self.name,
            "action": "Deduplication & source merging",
            "result": f"{len(all_sources)} raw → {len(unique_sources)} unique sources.",
        })

        # Step 4: Summarization
        summary, key_points, summary_step = self.summarizer_agent.run(topic, unique_sources)
        agent_log.append(summary_step)

        # Step 5: Final wrap-up
        agent_log.append({
            "agent": self.name,
            "action": "Research pipeline complete",
            "result": f"Compiled report with {len(unique_sources)} sources and {len(key_points)} key points.",
        })

        return {
            "topic": topic,
            "summary": summary,
            "key_points": key_points,
            "sources": unique_sources,
            "agent_log": agent_log,
            "created_at": datetime.utcnow().isoformat(),
        }