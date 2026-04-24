export default function CriticPanel({ criticResult, iterations }) {
  if (!criticResult) return null

  const { verdict, confidence_score, flagged_claims, knowledge_gaps } = criticResult
  
  let color = '#22c55e' // emerald-500
  let bg = '#dcfce7'
  let text = '#166534'
  if (confidence_score < 75) {
    color = '#f59e0b' // amber-500
    bg = '#fef3c7'
    text = '#92400e'
  }
  if (confidence_score <= 50) {
    color = '#ef4444' // red-500
    bg = '#fee2e2'
    text = '#991b1b'
  }

  return (
    <div style={{ background: 'var(--surface)', border: `1px solid ${color}`, borderRadius: '12px', padding: '16px 20px', marginBottom: 24 }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 16 }}>
        <h3 style={{ margin: 0, fontSize: '16px', fontWeight: 600, display: 'flex', alignItems: 'center', gap: 8 }}>
          🛡️ Verification Result
        </h3>
        <span style={{ background: bg, color: text, padding: '4px 10px', borderRadius: '4px', fontSize: '13px', fontWeight: 600 }}>
          {verdict.replace('_', ' ').toUpperCase()} ({iterations} iters)
        </span>
      </div>

      <div style={{ marginBottom: 16 }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '13px', marginBottom: 6 }}>
          <span style={{ color: 'var(--text-sec)' }}>Confidence Score</span>
          <span style={{ fontWeight: 600 }}>{confidence_score}%</span>
        </div>
        <div style={{ width: '100%', background: 'var(--border)', borderRadius: '999px', height: '8px' }}>
          <div style={{ background: color, height: '8px', borderRadius: '999px', width: `${Math.min(100, Math.max(0, confidence_score))}%` }} />
        </div>
      </div>

      {flagged_claims?.length > 0 && (
        <div style={{ marginBottom: 12 }}>
          <h4 style={{ margin: '0 0 6px 0', fontSize: '13px', fontWeight: 600, color: '#ef4444' }}>⚠️ Flagged Claims (Removed/Unverified)</h4>
          <ul style={{ margin: 0, paddingLeft: 20, fontSize: '13px', color: 'var(--text-sec)', gap: 4, display: 'flex', flexDirection: 'column' }}>
            {flagged_claims.map((claim, i) => <li key={i}>{claim}</li>)}
          </ul>
        </div>
      )}

      {knowledge_gaps?.length > 0 && (
        <div style={{ marginBottom: 12 }}>
          <h4 style={{ margin: '0 0 6px 0', fontSize: '13px', fontWeight: 600, color: '#f59e0b' }}>🔍 Knowledge Gaps</h4>
          <ul style={{ margin: 0, paddingLeft: 20, fontSize: '13px', color: 'var(--text-sec)', gap: 4, display: 'flex', flexDirection: 'column' }}>
            {knowledge_gaps.map((gap, i) => <li key={i}>{gap}</li>)}
          </ul>
        </div>
      )}
    </div>
  )
}
