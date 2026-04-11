import { useEffect } from 'react'
import { useResearch } from './hooks/useResearch'
import SearchBar from './components/SearchBar'
import ResearchCard from './components/ResearchCard'
import HistoryPanel from './components/HistoryPanel'
import LoadingState from './components/LoadingState'

export default function App() {
  const {
    result, loading, error,
    sessions, research,
    loadSessions, loadSession, deleteSession,
  } = useResearch()

  useEffect(() => { loadSessions() }, [loadSessions])

  const activeId = result?.session_id ?? null

  return (
    <div className="app-shell">

      <header className="top-bar">
        <h1>Research Assistant</h1>
        <span className="subtitle">Gemini · Wikipedia · DuckDuckGo · Multi-Agent</span>
      </header>

      <HistoryPanel
        sessions={sessions}
        activeId={activeId}
        onSelect={loadSession}
        onDelete={deleteSession}
      />

      <main className="main-content">
        <SearchBar onSearch={research} loading={loading} />

        {error && <div className="error-box">⚠ {error}</div>}

        {loading && <LoadingState />}

        {!loading && result && <ResearchCard result={result} />}

        {!loading && !result && !error && (
          <div style={{ paddingTop: 48 }}>
            <p className="section-label" style={{ marginBottom: 16 }}>How it works</p>
            <div style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
              {[
                ['SearchAgent',       'Queries DuckDuckGo for recent web results on your topic'],
                ['WikiAgent',         'Fetches the relevant Wikipedia article for background context'],
                ['OrchestratorAgent', 'Merges and deduplicates all sources into one clean list'],
                ['SummarizerAgent',   'Sends sources to Gemini 1.5 Flash — returns summary + key points'],
              ].map(([agent, desc]) => (
                <div key={agent} className="log-step" style={{ background: 'var(--surface)', padding: '10px 14px' }}>
                  <span className="log-agent">[{agent}]</span>
                  <span className="log-action">{desc}</span>
                </div>
              ))}
            </div>
          </div>
        )}
      </main>
    </div>
  )
}
