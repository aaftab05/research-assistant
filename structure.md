research-assistant/
├── .env.example
├── README.md
│
├── backend/                          ← 14 files
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   ├── requirements.txt
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── orchestrator.py
│   │   ├── search_agent.py
│   │   ├── wiki_agent.py
│   │   └── summarizer_agent.py
│   ├── tools/
│   │   ├── __init__.py
│   │   ├── ddg_search.py
│   │   └── wikipedia_tool.py
│   └── models/
│       ├── __init__.py
│       └── schemas.py
│
└── frontend/                         ← 13 files
    ├── package.json                  ← FILE 1
    ├── vite.config.js                ← FILE 2
    ├── public/
    │   └── index.html                ← FILE 3
    └── src/
        ├── main.jsx                  ← FILE 4
        ├── App.jsx                   ← FILE 5
        ├── styles/
        │   └── index.css             ← FILE 6
        ├── hooks/
        │   └── useResearch.js        ← FILE 7
        └── components/
            ├── SearchBar.jsx         ← FILE 8
            ├── ResearchCard.jsx      ← FILE 9
            ├── SourceList.jsx        ← FILE 10
            ├── AgentLog.jsx          ← FILE 11
            ├── HistoryPanel.jsx      ← FILE 12
            └── LoadingState.jsx      ← FILE 13