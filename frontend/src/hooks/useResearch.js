import { useState, useCallback } from 'react'

const API = '' // proxied by Vite to http://localhost:8000

export function useResearch() {
  const [result, setResult]   = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError]     = useState(null)
  const [sessions, setSessions] = useState([])
  const [outputFormat, setOutputFormat] = useState('Standard')

  // Run the full research pipeline
  const research = useCallback(async (topic, depth = 'standard') => {
    setLoading(true)
    setError(null)
    setResult(null)
    try {
      const res = await fetch(`${API}/api/research`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ topic, depth, output_format: outputFormat }),
      })
      if (!res.ok) {
        const err = await res.json()
        throw new Error(err.detail || 'Research failed')
      }
      const data = await res.json()
      setResult(data)
      setSessions(prev => [
        { id: data.session_id, topic: data.topic, summary: data.summary, created_at: data.created_at },
        ...prev.filter(s => s.id !== data.session_id),
      ])
    } catch (e) {
      setError(e.message)
    } finally {
      setLoading(false)
    }
  }, [outputFormat])

  // Load all past sessions into sidebar
  const loadSessions = useCallback(async () => {
    try {
      const res = await fetch(`${API}/api/sessions`)
      const data = await res.json()
      setSessions(data)
    } catch { /* silent fail */ }
  }, [])

  // Load a specific session by id
  const loadSession = useCallback(async (id) => {
    setLoading(true)
    setError(null)
    try {
      const res = await fetch(`${API}/api/sessions/${id}`)
      if (!res.ok) throw new Error('Session not found')
      const data = await res.json()
      setResult(data)
    } catch (e) {
      setError(e.message)
    } finally {
      setLoading(false)
    }
  }, [])

  // Delete a session
  const deleteSession = useCallback(async (id) => {
    try {
      await fetch(`${API}/api/sessions/${id}`, { method: 'DELETE' })
      setSessions(prev => prev.filter(s => s.id !== id))
      setResult(prev => (prev?.session_id === id ? null : prev))
    } catch { /* silent fail */ }
  }, [])

  return { result, loading, error, sessions, outputFormat, setOutputFormat, research, loadSessions, loadSession, deleteSession }
}
