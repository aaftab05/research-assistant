# 🔬 Research Assistant

A multi-agent AI research assistant powered by **Gemini 1.5 Flash (free tier)**, **Wikipedia**, and **DuckDuckGo** — with a React frontend and FastAPI backend.

---

## 📁 Project Structure

```
research-assistant/
├── backend/
│   ├── main.py                  # FastAPI entry point
│   ├── config.py                # Settings & env vars
│   ├── database.py              # SQLite async helpers
│   ├── agents/
│   │   ├── orchestrator.py      # Master agent pipeline
│   │   ├── search_agent.py      # DuckDuckGo agent
│   │   ├── wiki_agent.py        # Wikipedia agent
│   │   └── summarizer_agent.py  # Gemini summarizer
│   ├── tools/
│   │   ├── ddg_search.py        # DuckDuckGo tool
│   │   └── wikipedia_tool.py    # Wikipedia tool
│   ├── models/
│   │   └── schemas.py           # Pydantic schemas
│   ├── db/                      # SQLite DB (auto-created)
│   └── requirements.txt
│
├── frontend/
│   ├── public/index.html
│   ├── src/
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   ├── components/
│   │   │   ├── SearchBar.jsx
│   │   │   ├── ResearchCard.jsx
│   │   │   ├── SourceList.jsx
│   │   │   ├── HistoryPanel.jsx
│   │   │   ├── AgentLog.jsx
│   │   │   └── LoadingState.jsx
│   │   ├── hooks/useResearch.js
│   │   └── styles/index.css
│   ├── package.json
│   └── vite.config.js
│
├── .env.example
└── README.md
```

---

## ⚡ Quick Start

### 1. Clone & enter project
```bash
cd research-assistant
```

### 2. Set up backend
```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Add your Gemini API key
```bash
cp ../.env.example .env
# Edit .env and add your key from https://aistudio.google.com/app/apikey
```

### 4. Run the backend
```bash
uvicorn main:app --reload --port 8000
```

### 5. Set up & run the frontend (new terminal)
```bash
cd frontend
npm install
npm run dev
```

### 6. Open the app
Navigate to **http://localhost:5173**

---

## 🤖 Agent Pipeline

```
User Query
    │
    ▼
OrchestratorAgent
    ├── SearchAgent  ──► DuckDuckGo  ──► Web results
    ├── WikiAgent    ──► Wikipedia   ──► Article summary
    │
    ├── [Merge & Deduplicate sources]
    │
    └── SummarizerAgent ──► Gemini 1.5 Flash ──► Summary + Key Points
```

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/research` | Run research pipeline |
| GET | `/api/sessions` | List all sessions |
| GET | `/api/sessions/{id}` | Get a session |
| DELETE | `/api/sessions/{id}` | Delete a session |
| GET | `/health` | Health check |

### POST /api/research
```json
{
  "topic": "Quantum computing",
  "depth": "standard"   // "quick" | "standard" | "deep"
}
```

---

## 🛠 Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | React 18 + Vite |
| Backend | FastAPI + Uvicorn |
| LLM | Gemini 1.5 Flash (free) |
| Web Search | DuckDuckGo Search |
| Encyclopedia | Wikipedia API |
| Database | SQLite (aiosqlite) |
| Agents | Simulated pipeline functions |
