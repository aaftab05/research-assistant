import { useState } from 'react'

export default function SearchBar({ onSearch, loading }) {
  const [topic, setTopic] = useState('')
  const [depth, setDepth] = useState('standard')

  const handleSubmit = () => {
    const t = topic.trim()
    if (!t || loading) return
    onSearch(t, depth)
  }

  return (
    <div className="search-section">
      <span className="search-label">Research Topic</span>
      <div className="search-row">
        <input
          className="search-input"
          placeholder="e.g. Quantum computing, Climate change, CRISPR…"
          value={topic}
          onChange={e => setTopic(e.target.value)}
          onKeyDown={e => e.key === 'Enter' && handleSubmit()}
          disabled={loading}
        />
        <select
          className="depth-select"
          value={depth}
          onChange={e => setDepth(e.target.value)}
          disabled={loading}
        >
          <option value="quick">Quick</option>
          <option value="standard">Standard</option>
          <option value="deep">Deep</option>
        </select>
        <button
          className="search-btn"
          onClick={handleSubmit}
          disabled={loading || !topic.trim()}
        >
          {loading ? 'Working…' : 'Research →'}
        </button>
      </div>
    </div>
  )
}
