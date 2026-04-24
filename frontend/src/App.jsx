import { useEffect } from 'react'
import { useResearch } from './hooks/useResearch'
import SearchBar from './components/SearchBar'
import ResearchCard from './components/ResearchCard'
import HistoryPanel from './components/HistoryPanel'
import LoadingState from './components/LoadingState'
import FormatSelector from './components/FormatSelector'

export default function App() {
  const {
    result, loading, error,
    sessions, outputFormat, setOutputFormat, research,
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
        <FormatSelector outputFormat={outputFormat} setOutputFormat={setOutputFormat} />
        <SearchBar onSearch={research} loading={loading} />

        {error && <div className="error-box">⚠ {error}</div>}

        {loading && <LoadingState />}

        {!loading && result && <ResearchCard result={result} />}

        {!loading && !result && !error && (
          <div style={{ paddingTop: 48 }}>
            <p className="section-label" style={{ marginBottom: 16 }}>How it works</p>
            <div style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
              {[
                ['PlannerAgent',      'Breaks your topic into targeted sub-queries. Uses gap feedback to re-plan on each iteration.'],
                ['SearchAgent',       'Queries DuckDuckGo for recent live web results on each sub-query.'],
                ['WikiAgent',         'Fetches the relevant Wikipedia article for dense background context.'],
                ['OrchestratorAgent', 'LangGraph StateGraph — routes agents, deduplicates sources, manages iteration state.'],
                ['SummarizerAgent',   'Drafts a comprehensive research report using Gemini 2.5 Flash.'],
                ['CriticAgent',       'Fact-checks the draft, scores confidence 0-100%, flags hallucinations & knowledge gaps.'],
                ['AcademicAgent',     'Reformats summaries into APA-cited academic reports.'],
                ['BloggerAgent',      'Converts research into SEO-optimized blog posts with CTAs.'],
                ['BriefingAgent',     'Condenses findings into structured executive briefings.'],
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
