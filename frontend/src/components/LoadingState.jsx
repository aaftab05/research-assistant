import { useEffect, useState } from 'react'

const STEPS = [
  { label: 'OrchestratorAgent → initializing loop',     delay: 0    },
  { label: 'PlannerAgent → breaking topic down',        delay: 500  },
  { label: 'SearchAgent → querying DuckDuckGo',         delay: 1500 },
  { label: 'WikiAgent → fetching Wikipedia article',    delay: 2400 },
  { label: 'Merging & deduplicating sources',           delay: 3100 },
  { label: 'SummarizerAgent → drafting report',         delay: 4000 },
  { label: 'CriticAgent → verifying claims & gaps',     delay: 5500 },
  { label: 'FormatAgent → structuring final output',    delay: 6800 },
  { label: 'Pipeline finalizing...',                    delay: 8000 },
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
