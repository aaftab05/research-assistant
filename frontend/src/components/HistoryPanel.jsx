function formatDate(iso) {
  try {
    return new Date(iso).toLocaleDateString(undefined, {
      month: 'short', day: 'numeric',
    })
  } catch { return '' }
}

export default function HistoryPanel({ sessions, activeId, onSelect, onDelete }) {
  return (
    <aside className="sidebar">
      <div className="sidebar-header">Research History</div>

      {sessions.length === 0 ? (
        <div className="empty-state">
          No sessions yet.<br />Run your first research query to get started.
        </div>
      ) : (
        sessions.map(s => (
          <div
            key={s.id}
            className={`history-item ${activeId === s.id ? 'active' : ''}`}
            onClick={() => onSelect(s.id)}
          >
            <button
              className="history-delete"
              title="Delete session"
              onClick={e => { e.stopPropagation(); onDelete(s.id) }}
            >
              ✕
            </button>
            <div className="history-topic">{s.topic}</div>
            <div className="history-date">{formatDate(s.created_at)}</div>
          </div>
        ))
      )}
    </aside>
  )
}
