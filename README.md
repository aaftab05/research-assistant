# 🧠 Multi-Agent Research Assistant

A fully agentic AI research pipeline powered by **LangGraph**, **Google Gemini 2.5 Flash**, and a team of **9 specialized agents** that search the web, verify facts, and produce polished research reports — with real-time performance telemetry.

## ✨ Features

- **LangGraph StateGraph** orchestration with cyclical Evaluator-Optimizer loop
- **9 Specialized Agents**: Planner, Search, Wiki, Summarizer, Critic, Academic, Blogger, Briefing, Orchestrator
- **Hallucination Detection** via CriticAgent (confidence score 0–100%)
- **Adaptive Replanning** — CriticAgent feeds knowledge gaps back to PlannerAgent
- **Multi-Format Output** — Standard, Academic (APA), Blog (SEO), Executive Briefing
- **Live Performance Telemetry** — Latency, RAM, Tokens, API calls
- **Session History** — All research persisted in SQLite

## 🏗️ Architecture

```
User → FastAPI → LangGraph StateGraph
                    ├── PlannerAgent   (sub-query generation)
                    ├── SearchAgent    (DuckDuckGo)
                    ├── WikiAgent      (Wikipedia)
                    ├── SummarizerAgent (Gemini 2.5 Flash)
                    ├── CriticAgent    (fact-checking + gaps)
                    └── Formatter Agents (Academic / Blog / Briefing)
```

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Agentic Framework | LangGraph |
| LLM | Google Gemini 2.5 Flash |
| Backend | FastAPI + aiosqlite |
| Web Search | DuckDuckGo Search (HTML backend) |
| Frontend | React + Vite |
| Monitoring | psutil |

## 🚀 Getting Started

### Prerequisites
- Python 3.11+
- Node.js 18+
- Google Gemini API Key ([get one free](https://aistudio.google.com/app/apikey))

### Backend Setup

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# Mac / Linux
source venv/bin/activate

pip install -r requirements.txt
```

Create a `.env` file in `backend/`:
```env
GEMINI_API_KEY=your_key_here
```

Start the backend:
```bash
uvicorn main:app --reload --port 8000
```

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Open [http://localhost:5173](http://localhost:5173) in your browser.

## 📊 Evaluation Metrics

Each research session tracks and displays:
- ⏱️ **Execution Time** — full pipeline latency
- 🧠 **RAM Usage** — Python process memory delta
- 🪙 **Tokens Used** — Gemini prompt + completion tokens
- 🤖 **LLM API Calls** — total Gemini invocations
- 🔍 **Search Requests** — DuckDuckGo + Wikipedia calls

## 🔄 Agentic Loop

1. **PlannerAgent** breaks topic into targeted sub-queries
2. **SearchAgent** + **WikiAgent** retrieve live sources
3. **SummarizerAgent** drafts a comprehensive report
4. **CriticAgent** scores confidence and flags hallucinations
5. If `verdict = revision_needed` → knowledge gaps fed back into LangGraph state → loop restarts
6. If `verdict = approved` → selected **Formatter Agent** structures the final output

## 📁 Project Structure

```
research-assistant/
├── backend/
│   ├── agents/
│   │   ├── orchestrator.py      # LangGraph StateGraph
│   │   ├── planner_agent.py
│   │   ├── search_agent.py
│   │   ├── wiki_agent.py
│   │   ├── summarizer_agent.py
│   │   ├── critic_agent.py
│   │   ├── academic_agent.py
│   │   ├── blogger_agent.py
│   │   └── briefing_agent.py
│   ├── models/schemas.py
│   ├── tools/ddg_search.py
│   ├── database.py
│   ├── config.py
│   └── main.py
└── frontend/
    └── src/
        ├── components/
        │   ├── FormatSelector.jsx
        │   ├── CriticPanel.jsx
        │   ├── TelemetryPanel.jsx
        │   ├── LoadingState.jsx
        │   └── ResearchCard.jsx
        ├── hooks/useResearch.js
        └── App.jsx
```

## 📄 License

MIT License — free to use, modify, and distribute.
