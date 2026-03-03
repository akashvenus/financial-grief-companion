import type { Persona, TriageResult, DraftResult } from './types'

const BASE = '/api'

async function request<T>(path: string, options?: RequestInit): Promise<T> {
  const res = await fetch(`${BASE}${path}`, {
    headers: { 'Content-Type': 'application/json' },
    ...options,
  })
  const data = await res.json()
  if (!res.ok) throw new Error(data.error || 'Request failed')
  return data as T
}

export const api = {
  getPersonas: () =>
    request<Persona[]>('/personas/'),

  getPersona: (id: string) =>
    request<Persona>(`/personas/${id}`),

  runTriage: (personaId: string) =>
    request<TriageResult>(`/triage/${personaId}`),

  generateHardshipLetter: (personaId: string, debtId: string) =>
    request<DraftResult>('/documents/hardship', {
      method: 'POST',
      body: JSON.stringify({ persona_id: personaId, debt_id: debtId }),
    }),

  generateVerificationLetter: (personaId: string, debtId: string) =>
    request<DraftResult>('/documents/verification', {
      method: 'POST',
      body: JSON.stringify({ persona_id: personaId, debt_id: debtId }),
    }),
}