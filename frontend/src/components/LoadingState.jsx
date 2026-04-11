import { useEffect, useState } from 'react'

const STEPS = [
  { label: 'OrchestratorAgent → planning pipeline',     delay: 0    },
  { label: 'SearchAgent → querying DuckDuckGo',         delay: 700  },
  { label: 'WikiAgent → fetching Wikipedia article',    delay: 1500 },
  { label: 'Merging & deduplicating sources',           delay: 2400 },
  { label: 'SummarizerAgent → calling Gemini API',      delay: 3300 },
  { label: 'Compiling final report…',                   delay: 4500 },
]

export default function LoadingState() {
  const [visible, setVisible] = useState(0)

  useEffect(() => {
    const timers = STEPS.map((s, i) =>
      setTimeout(() => setVisible(i + 1), s.delay)
    )
    return () => timers.forEach(clearTimeout)
  }, [])

  return (
    <div className="loading-state">
      <p className="section-label">Running agent pipeline</p>
      <div className="loading-steps">
        {STEPS.map((s, i) => {
          if (i >= visible) return null
          const state = i < visible - 1 ? 'done' : 'active'
          return (
            <div
              key={i}
              className={`loading-step ${state}`}
              style={{ animationDelay: `0ms` }}
            >
              <span className={`step-dot ${state === 'active' ? 'pulse' : ''}`} />
              <span>{state === 'done' ? '✓  ' : ''}{s.label}</span>
            </div>
          )
        })}
      </div>
    </div>
  )
}
