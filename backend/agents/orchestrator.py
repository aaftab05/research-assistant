import time
import psutil
import os
import operator
from typing import TypedDict, Annotated, Sequence
from datetime import datetime
import logging

from langgraph.graph import StateGraph, END
from agents.search_agent import SearchAgent
from agents.wiki_agent import WikiAgent
from agents.summarizer_agent import SummarizerAgent
from agents.planner_agent import PlannerAgent
from agents.critic_agent import CriticAgent
from agents.academic_agent import AcademicAgent
from agents.blogger_agent import BloggerAgent
from agents.briefing_agent import BriefingAgent

logger = logging.getLogger(__name__)

class AgentState(TypedDict):
    topic: str
    depth: str
    output_format: str
    max_iters: int
    iteration: int
    knowledge_gaps: list[str]
    seen_urls: set[str]
    all_sources: list[dict]
    summary: str
    key_points: list[str]
    critic_result: dict
    agent_log: Annotated[list[dict], operator.add]
    tokens: int
    llm_api_calls: int
    search_requests: int

class OrchestratorAgent:
    name = "OrchestratorAgent"

    def __init__(self):
        self.planner = PlannerAgent()
        self.search_agent = SearchAgent()
        self.wiki_agent = WikiAgent()
        self.summarizer = SummarizerAgent()
        self.critic = CriticAgent()
        
        self.formatters = {
            "Academic": AcademicAgent(),
            "Blog": BloggerAgent(),
            "Briefing": BriefingAgent(),
        }

        # Build Graph
        workflow = StateGraph(AgentState)
        workflow.add_node("gather_info", self.gather_info_node)
        workflow.add_node("draft_summary", self.draft_summary_node)
        workflow.add_node("critique", self.critique_node)
        workflow.add_node("format_output", self.format_output_node)

        workflow.set_entry_point("gather_info")
        workflow.add_edge("gather_info", "draft_summary")
        workflow.add_edge("draft_summary", "critique")

        workflow.add_conditional_edges(
            "critique",
            self.route_critique,
            {
                "format_output": "format_output",
                "gather_info": "gather_info"
            }
        )
        workflow.add_edge("format_output", END)
        self.app = workflow.compile()

    def gather_info_node(self, state: AgentState):
        log = []
        tokens = state.get("tokens", 0)
        llm_calls = state.get("llm_api_calls", 0)
        search_requests = state.get("search_requests", 0)

        log.append({
            "agent": self.name,
            "action": f"--- ITERATION {state['iteration']} ---",
            "result": "Planning & Retrieval Phase via LangGraph State"
        })

        # Planner Agent utilizes state knowledge gaps (Learning from Feedback)
        queries, p_step = self.planner.plan(state["topic"], state.get("knowledge_gaps"))
        log.append(p_step)
        tokens += p_step.get("tokens", 0)
        llm_calls += 1

        new_sources = []
        for q in queries:
            web_s, s_step = self.search_agent.run(q, state["depth"])
            log.append(s_step)
            new_sources.extend(web_s)
            search_requests += 1

        if state["iteration"] == 1:
            wiki_s, w_step = self.wiki_agent.run(state["topic"])
            log.append(w_step)
            new_sources.extend(wiki_s)
            search_requests += 1

        # Deduplicate
        unique_new = []
        seen = set(state.get("seen_urls", []))
        for src in new_sources:
            if src["url"] not in seen:
                seen.add(src["url"])
                unique_new.append(src)

        log.append({
            "agent": self.name,
            "action": "Deduplication via Orchestrator",
            "result": f"Added {len(unique_new)} unique sources.",
        })

        all_sources = state.get("all_sources", []) + unique_new

        return {
            "seen_urls": seen,
            "all_sources": all_sources,
            "agent_log": log,
            "tokens": tokens,
            "llm_api_calls": llm_calls,
            "search_requests": search_requests
        }

    def draft_summary_node(self, state: AgentState):
        time.sleep(2)  # respect Gemini free-tier rate limit (5 RPM)
        summary, key_points, s_step = self.summarizer.run(state["topic"], state["all_sources"])
        return {
            "summary": summary,
            "key_points": key_points,
            "agent_log": [s_step],
            "tokens": state.get("tokens", 0) + s_step.get("tokens", 0),
            "llm_api_calls": state.get("llm_api_calls", 0) + 1
        }

    def critique_node(self, state: AgentState):
        time.sleep(2)  # respect Gemini free-tier rate limit (5 RPM)
        critic_result, c_step = self.critic.review(state["topic"], state["summary"], state["all_sources"])
        return {
            "critic_result": critic_result,
            "knowledge_gaps": critic_result.get("knowledge_gaps", []),
            "agent_log": [c_step],
            "tokens": state.get("tokens", 0) + c_step.get("tokens", 0),
            "llm_api_calls": state.get("llm_api_calls", 0) + 1,
            "iteration": state["iteration"] + 1
        }

    def route_critique(self, state: AgentState):
        verdict = state["critic_result"].get("verdict", "approved")
        if verdict == "approved" or state["iteration"] > state["max_iters"]:
            return "format_output"
        return "gather_info"

    def format_output_node(self, state: AgentState):
        log = []
        tokens = state.get("tokens", 0)
        llm_calls = state.get("llm_api_calls", 0)
        summary = state["summary"]

        fmt = state["output_format"]
        if fmt in self.formatters:
            formatter = self.formatters[fmt]
            if fmt == "Academic":
                summary, f_step = formatter.format(state["topic"], state["summary"], state["all_sources"])
            else:
                summary, f_step = formatter.format(state["topic"], state["summary"], state["key_points"])
            log.append(f_step)
            tokens += f_step.get("tokens", 0)
            llm_calls += 1

        log.append({
            "agent": self.name,
            "action": "LangGraph Execution Complete",
            "result": f"Final state reached after {state['iteration'] - 1} iterations."
        })

        return {
            "summary": summary,
            "agent_log": log,
            "tokens": tokens,
            "llm_api_calls": llm_calls
        }

    def run(self, topic: str, depth: str = "standard", output_format: str = "Standard", max_iters: int = 3) -> dict:
        start_time = time.time()
        process = psutil.Process(os.getpid())
        mem_before = process.memory_info().rss

        initial_state = {
            "topic": topic,
            "depth": depth,
            "output_format": output_format,
            "max_iters": max_iters,
            "iteration": 1,
            "knowledge_gaps": [],
            "seen_urls": set(),
            "all_sources": [],
            "summary": "",
            "key_points": [],
            "critic_result": {},
            "agent_log": [{
                "agent": self.name,
                "action": f"Started LangGraph pipeline: '{topic}' (format={output_format})",
                "result": f"Up to {max_iters} iterations.",
            }],
            "tokens": 0,
            "llm_api_calls": 0,
            "search_requests": 0
        }

        # Invoke the LangGraph State Engine
        final_state = self.app.invoke(initial_state)

        mem_after = process.memory_info().rss
        ram_used_mb = max(0, mem_after - mem_before) / (1024 * 1024)
        latency = round(time.time() - start_time, 2)

        metrics = {
            "total_latency_seconds": latency,
            "ram_usage_mb": round(ram_used_mb, 2),
            "total_llm_api_calls": final_state.get("llm_api_calls", 0),
            "total_tokens": final_state.get("tokens", 0),
            "total_search_requests": final_state.get("search_requests", 0)
        }

        # Handle formatting output properly from the final state iteration count
        iters_done = final_state["iteration"] - 1

        return {
            "topic": final_state["topic"],
            "summary": final_state["summary"],
            "key_points": final_state["key_points"],
            "sources": final_state["all_sources"],
            "agent_log": final_state["agent_log"],
            "critic_result": final_state["critic_result"] if final_state.get("critic_result") else None,
            "iterations": iters_done,
            "output_format": final_state["output_format"],
            "metrics": metrics,
            "created_at": datetime.utcnow().isoformat(),
        }