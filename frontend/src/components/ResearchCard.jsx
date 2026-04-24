import SourceList from './SourceList'
import AgentLog from './AgentLog'
import CriticPanel from './CriticPanel'
import TelemetryPanel from './TelemetryPanel'

function formatDate(iso) {
  try {
    return new Date(iso).toLocaleString(undefined, {
      month: 'short', day: 'numeric', year: 'numeric',
      hour: '2-digit', minute: '2-digit',
    })
  } catch { return iso }
}

export default function ResearchCard({ result }) {
  if (!result) return null
  const { topic, summary, key_points, sources, agent_log, critic_result, metrics, iterations, output_format, created_at, session_id } = result

  return (
    <div>
      {/* Header */}
      <div className="result-header">
        <h2 className="result-topic">{topic}</h2>
        <span className="result-meta">
          {formatDate(created_at)} · {sources?.length || 0} sources · Format: {output_format || 'Standard'} · Session #{session_id}
        </span>
      </div>

      {/* Critic Verification */}
      <CriticPanel criticResult={critic_result} iterations={iterations} />

      {/* Telemetry */}
      <TelemetryPanel metrics={metrics} />

      {/* Summary */}
      {summary && <p className="summary-text">{summary}</p>}

      {/* Key Points */}
      {key_points?.length > 0 && (
        <div style={{ marginBottom: 32 }}>
          <p className="section-label">Key Points</p>
          <ul className="key-points">
            {key_points.map((pt, i) => (
              <li className="key-point" key={i}>
                <span className="key-point-num">0{i + 1}</span>
                <span>{pt}</span>
              </li>
            ))}
          </ul>
        </div>
      )}

      {/* Sources */}
      <SourceList sources={sources} />

      {/* Agent Log */}
      <AgentLog steps={agent_log} />
    </div>
  )
}
