export default function FormatSelector({ outputFormat, setOutputFormat }) {
  const formats = ['Standard', 'Academic', 'Blog', 'Briefing']
  
  return (
    <div style={{ marginBottom: 24, display: 'flex', gap: 8, alignItems: 'center' }}>
      <span style={{ fontSize: '14px', color: '#5f6368', fontWeight: 500 }}>Output Format:</span>
      <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap' }}>
        {formats.map(f => (
          <button
            key={f}
            onClick={() => setOutputFormat(f)}
            style={{
              padding: '6px 12px',
              borderRadius: '6px',
              border: `1px solid ${outputFormat === f ? 'var(--primary)' : 'var(--border)'}`,
              background: outputFormat === f ? 'var(--primary-light)' : 'var(--surface)',
              color: outputFormat === f ? 'var(--primary)' : 'var(--text-main)',
              fontSize: '14px',
              fontWeight: 500,
              cursor: 'pointer',
              transition: 'all 0.2s',
            }}
          >
            {f}
          </button>
        ))}
      </div>
    </div>
  )
}
