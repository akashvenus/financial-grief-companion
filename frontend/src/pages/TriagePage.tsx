import { useState, useEffect } from 'react'
import { api } from '../lib/api'
import type { Persona, TriageResult } from '../lib/types'
import PersonaSelector from '../components/PersonaSelector'
import UrgencyCard from '../components/UrgencyCard'
import Spinner from '../components/Spinner'

const severityConfig = {
  CRITICAL: { label: 'Critical', color: 'text-rust', bg: 'bg-rust/10 border-rust/20' },
  HIGH:     { label: 'High',     color: 'text-amber', bg: 'bg-amber/10 border-amber/20' },
  MEDIUM:   { label: 'Medium',   color: 'text-slate', bg: 'bg-slate/10 border-slate/20' },
}

export default function TriagePage() {
  const [personas,  setPersonas]  = useState<Persona[]>([])
  const [selected,  setSelected]  = useState<Persona | null>(null)
  const [result,    setResult]    = useState<TriageResult | null>(null)
  const [loading,   setLoading]   = useState(false)
  const [error,     setError]     = useState<string | null>(null)

  // useEffect(() => {
  //   async function fetchPersonas(){
  //     try{
  //       const req = await api.getPersonas()
  //       setPersonas(req)
  //     }
  //     catch(e){
  //       setError('Could not load personas')
  //     }
  //   }

  //   fetchPersonas()
  //   // api.getPersonas().then(setPersonas).catch(() => setError('Could not load personas'))
  // }, [])

  useEffect(() => {
    api.getPersonas().then(setPersonas).catch(() => setError('Could not load personas'))
  }, [])

  const runTriage = async (persona: Persona) => {
    setSelected(persona)
    setResult(null)
    setError(null)
    setLoading(true)
    try {
      const r = await api.runTriage(persona.id)
      setResult(r)
    } catch (e: any) {
      setError(e.message)
    } finally {
      setLoading(false)
    }
  }

  // const sev = result ? severityConfig[result.overall_severity] : null
  const severityKey = (result?.overall_severity?.toUpperCase() ?? 'MEDIUM') as keyof typeof severityConfig
  const sev = result ? (severityConfig[severityKey] ?? severityConfig['MEDIUM']) : null

  return (
    <div className="min-h-screen">
      <div className="max-w-6xl mx-auto px-6 py-12">

        {/* Header */}
        <div className="mb-10 animate-fade-up opacity-0">
          <p className="section-label mb-2">Use Case 1</p>
          <h1 className="font-display text-4xl font-bold text-ink mb-3">
            Financial Triage
          </h1>
          <p className="text-slate/70 max-w-lg leading-relaxed">
            Select a demo profile. The AI will classify every debt and legal notice by urgency
            and flag any predatory lending — using Canadian law.
          </p>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-[360px_1fr] gap-8">

          {/* Left — Persona Selector */}
          <div className="card p-6">
            {personas.length === 0
              ? <Spinner message="Loading profiles…" />
              : <PersonaSelector personas={personas} selected={selected} onSelect={runTriage} />
            }
          </div>

          {/* Right — Results */}
          <div className="space-y-6">

            {/* Idle state */}
            {!loading && !result && !error && (
              <div className="card p-12 flex flex-col items-center justify-center text-center animate-fade-in opacity-0">
                <div className="text-5xl mb-4 opacity-30">⚖</div>
                <p className="font-display text-xl text-ink/40">Select a profile to begin triage</p>
                <p className="text-sm text-mist mt-2">Results appear here</p>
              </div>
            )}

            {/* Loading */}
            {loading && (
              <div className="card p-12">
                <Spinner message="Running triage pipeline…" />
              </div>
            )}

            {/* Error */}
            {error && (
              <div className="card p-6 bg-rust/5 border-rust/20 animate-fade-in opacity-0">
                <p className="text-rust font-mono text-sm">{error}</p>
              </div>
            )}

            {/* Results */}
            {result && !loading && (
              <div className="space-y-6 animate-fade-in opacity-0">

                {/* Summary bar */}
                <div className={`card p-5 border ${sev?.bg}`}>
                  <div className="flex items-center justify-between flex-wrap gap-4">
                    <div>
                      <p className="section-label mb-1">Overall Severity</p>
                      <p className={`font-display text-2xl font-bold ${sev?.color}`}>
                        {sev?.label}
                      </p>
                    </div>
                    <div className="flex gap-6 text-sm">
                      <div>
                        <p className="section-label">Province</p>
                        <p className="font-mono font-medium text-ink">{result.province}</p>
                      </div>
                      <div>
                        <p className="section-label">Crisis</p>
                        <p className="font-mono font-medium text-ink">{result.crisis_type}</p>
                      </div>
                      <div>
                        <p className="section-label">Monthly Deficit</p>
                        <p className="font-mono font-medium text-rust">
                          −${result.monthly_deficit.toLocaleString()} CAD
                        </p>
                      </div>
                    </div>
                  </div>
                </div>

                {/* Urgency Items */}
                <div className="card p-6">
                  <p className="section-label mb-4">
                    Urgency Items — {result.urgency_items.length} issues identified
                  </p>
                  <div className="space-y-3">
                    {result.urgency_items.map((item, i) => (
                      <UrgencyCard key={i} item={item} index={i} />
                    ))}
                  </div>
                </div>

                {/* Predatory Warnings */}
                {result.predatory_warnings.length > 0 && (
                  <div className="card p-6 bg-rust/5 border-rust/15">
                    <p className="section-label text-rust mb-4">
                      ⚠ Predatory Lending Detected
                    </p>
                    <div className="space-y-4">
                      {result.predatory_warnings.map((w, i) => (
                        <div
                          key={i}
                          style={{ animationDelay: `${i * 60}ms` }}
                          className="animate-fade-up opacity-0 bg-white/60 rounded-xl p-4 border border-rust/10"
                        >
                          <div className="flex items-center justify-between mb-2">
                            <p className="font-body font-semibold text-ink text-sm">{w.creditor}</p>
                            <span className="text-xs font-mono text-mist">{w.debt_type}</span>
                          </div>
                          <p className="text-xs text-rust/80 leading-relaxed mb-2">{w.warning}</p>
                          <div className="flex items-start gap-2">
                            <span className="text-sage text-xs mt-0.5">→</span>
                            <p className="text-xs font-medium text-sage">{w.safer_alternative}</p>
                          </div>
                        </div>
                      ))}
                    </div>
                  </div>
                )}

              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  )
}