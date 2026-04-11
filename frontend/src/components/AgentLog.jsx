import { useState } from 'react'

export default function AgentLog({ steps }) {
  const [open, setOpen] = useState(false)
  if (!steps?.length) return null

  return (
    <div className="agent-log">
      <div className="agent-log-header" onClick={() => setOpen(o => !o)}>
        <span>Agent Execution Log — {steps.length} steps</span>
        <span>{open ? '▲ hide' : '▼ show'}</span>
      </div>
      {open && (
        <div className="agent-log-body">
          {steps.map((step, i) => (
            <div className="log-step" key={i}>
              <span className="log-agent">[{step.agent}]</span>
              <div>
                <div className="log-action">{step.action}</div>
                <div className="log-result">{step.result}</div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
