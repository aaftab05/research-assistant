export default function SourceList({ sources }) {
  if (!sources?.length) return null

  return (
    <div style={{ marginBottom: 36 }}>
      <p className="section-label">Sources ({sources.length})</p>
      <div className="sources-grid">
        {sources.map((src, i) => (
          <a
            key={i}
            href={src.url}
            target="_blank"
            rel="noopener noreferrer"
            className="source-card"
          >
            <span className={`source-badge ${src.source_type === 'wikipedia' ? 'wiki' : 'web'}`}>
              {src.source_type === 'wikipedia' ? 'Wiki' : 'Web'}
            </span>
            <div>
              <div className="source-title">{src.title || src.url}</div>
              {src.snippet && (
                <div className="source-snippet">{src.snippet}</div>
              )}
            </div>
            <span className="source-arrow">↗</span>
          </a>
        ))}
      </div>
    </div>
  )
}
