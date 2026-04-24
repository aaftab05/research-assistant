function StatCard({ icon, label, value, subValue, color }) {
  return (
    <div style={{
      background: 'rgba(255,255,255,0.04)',
      border: '1px solid rgba(255,255,255,0.08)',
      borderRadius: '10px',
      padding: '14px 16px',
      flex: '1 1 140px',
      minWidth: 140,
    }}>
      <div style={{ fontSize: 22, marginBottom: 6 }}>{icon}</div>
      <div style={{ fontSize: 22, fontWeight: 700, color: color || 'var(--text-main)', lineHeight: 1.2 }}>
        {value}
      </div>
      {subValue && (
        <div style={{ fontSize: 11, color: 'var(--text-sec)', marginTop: 2 }}>{subValue}</div>
      )}
      <div style={{ fontSize: 12, color: 'var(--text-sec)', marginTop: 4 }}>{label}</div>
    </div>
  )
}

export default function TelemetryPanel({ metrics }) {
  if (!metrics) return null

  const {
    total_latency_seconds,
    ram_usage_mb,
    total_llm_api_calls,
    total_tokens,
    total_search_requests
  } = metrics

  // Colour signals
  const latencyColor = total_latency_seconds < 20 ? '#22c55e' : total_latency_seconds < 45 ? '#f59e0b' : '#ef4444'
  const tokenColor   = total_tokens < 10000 ? '#22c55e' : total_tokens < 30000 ? '#f59e0b' : '#ef4444'

  return (
    <div style={{
      background: 'var(--surface)',
      border: '1px solid rgba(255,255,255,0.07)',
      borderRadius: 12,
      padding: '16px 20px',
      marginBottom: 24,
    }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: 8, marginBottom: 14 }}>
        <h3 style={{ margin: 0, fontSize: 15, fontWeight: 600 }}>📊 Performance Telemetry</h3>
        <span style={{
          background: 'rgba(99,102,241,0.15)',
          color: '#818cf8',
          fontSize: 11,
          fontWeight: 600,
          padding: '2px 8px',
          borderRadius: 4,
        }}>LIVE METRICS</span>
      </div>

      <div style={{ display: 'flex', flexWrap: 'wrap', gap: 10 }}>
        <StatCard
          icon="⏱️"
          label="Execution Time"
          value={`${total_latency_seconds}s`}
          color={latencyColor}
        />
        <StatCard
          icon="🧠"
          label="RAM Peak Usage"
          value={`${ram_usage_mb} MB`}
          color="var(--text-main)"
        />
        <StatCard
          icon="🪙"
          label="Tokens Used"
          value={total_tokens.toLocaleString()}
          subValue="prompt + completion"
          color={tokenColor}
        />
        <StatCard
          icon="🤖"
          label="LLM API Calls"
          value={total_llm_api_calls}
          subValue="Gemini invocations"
          color="#a78bfa"
        />
        <StatCard
          icon="🔍"
          label="Search Requests"
          value={total_search_requests}
          subValue="DDG + Wikipedia"
          color="#38bdf8"
        />
      </div>
    </div>
  )
}
