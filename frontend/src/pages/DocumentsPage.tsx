import { useState, useEffect } from 'react'
import { api } from '../lib/api'
import type { Persona, Debt, DraftResult } from '../lib/types'
import PersonaSelector from '../components/PersonaSelector'
import Spinner from '../components/Spinner'

type LetterType = 'hardship' | 'verification'

const letterConfig = {
  hardship: {
    label:       'Hardship Letter',
    description: 'Requests a payment arrangement or temporary forbearance from the creditor.',
    cta:         'Generate Hardship Letter',
  },
  verification: {
    label:       'Debt Verification Letter',
    description: 'Demands proof of debt under provincial collection law before any further contact.',
    cta:         'Generate Verification Letter',
  },
}

export default function DocumentsPage() {
  const [personas,    setPersonas]    = useState<Persona[]>([])
  const [selected,    setSelected]    = useState<Persona | null>(null)
  const [selectedDebt, setSelectedDebt] = useState<Debt | null>(null)
  const [letterType,  setLetterType]  = useState<LetterType>('hardship')
  const [result,      setResult]      = useState<DraftResult | null>(null)
  const [loading,     setLoading]     = useState(false)
  const [error,       setError]       = useState<string | null>(null)
  const [copied,      setCopied]      = useState(false)

  useEffect(() => {
    api.getPersonas().then(setPersonas).catch(() => setError('Could not load personas'))
  }, [])

  const handleSelectPersona = (p: Persona) => {
    setSelected(p)
    setSelectedDebt(null)
    setResult(null)
    setError(null)
  }

  const generate = async () => {
    if (!selected || !selectedDebt) return
    setResult(null)
    setError(null)
    setLoading(true)
    try {
      const fn = letterType === 'hardship'
        ? api.generateHardshipLetter
        : api.generateVerificationLetter
      const r = await fn(selected.id, selectedDebt.id)
      setResult(r)
    } catch (e: any) {
      setError(e.message)
    } finally {
      setLoading(false)
    }
  }

  const copy = async () => {
    if (!result?.letter) return
    await navigator.clipboard.writeText(result.letter)
    setCopied(true)
    setTimeout(() => setCopied(false), 2000)
  }

  const debtTypeLabel = (type: string) =>
    type.replace(/_/g, ' ').replace(/\b\w/g, c => c.toUpperCase())

  return (
    <div className="min-h-screen">
      <div className="max-w-6xl mx-auto px-6 py-12">

        {/* Header */}
        <div className="mb-10 animate-fade-up opacity-0">
          <p className="section-label mb-2">Use Case 2</p>
          <h1 className="font-display text-4xl font-bold text-ink mb-3">
            Document Drafting
          </h1>
          <p className="text-slate/70 max-w-lg leading-relaxed">
            Generate a professional Canadian letter for any debt — hardship request or
            debt verification — citing the correct provincial consumer protection law.
          </p>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-[360px_1fr] gap-8">

          {/* Left — Controls */}
          <div className="space-y-5">

            {/* Persona selector */}
            <div className="card p-6">
              {personas.length === 0
                ? <Spinner message="Loading profiles…" />
                : <PersonaSelector personas={personas} selected={selected} onSelect={handleSelectPersona} />
              }
            </div>

            {/* Debt selector */}
            {selected && (
              <div className="card p-6 animate-fade-up opacity-0">
                <p className="section-label mb-3">Select a debt</p>
                <div className="space-y-2">
                  {selected.debts.map(debt => {
                    const isSelected = selectedDebt?.id === debt.id
                    return (
                      <button
                        key={debt.id}
                        onClick={() => { setSelectedDebt(debt); setResult(null) }}
                        className={`
                          w-full text-left px-4 py-3 rounded-xl border text-sm transition-all duration-150
                          ${isSelected
                            ? 'bg-ink text-paper border-ink'
                            : 'bg-white/60 border-cream hover:border-ink/30'
                          }
                        `}
                      >
                        <div className="flex justify-between items-center">
                          <span className={`font-medium ${isSelected ? 'text-paper' : 'text-ink'}`}>
                            {debt.creditor}
                          </span>
                          <span className={`font-mono text-xs ${isSelected ? 'text-paper/60' : 'text-mist'}`}>
                            ${debt.amount.toLocaleString()}
                          </span>
                        </div>
                        <p className={`text-xs mt-0.5 ${isSelected ? 'text-paper/60' : 'text-mist'}`}>
                          {debtTypeLabel(debt.type)} · {debt.months_behind}mo behind
                        </p>
                      </button>
                    )
                  })}
                </div>
              </div>
            )}

            {/* Letter type */}
            {selectedDebt && (
              <div className="card p-6 animate-fade-up opacity-0">
                <p className="section-label mb-3">Letter type</p>
                <div className="space-y-2">
                  {(Object.entries(letterConfig) as [LetterType, typeof letterConfig.hardship][]).map(([key, cfg]) => (
                    <button
                      key={key}
                      onClick={() => { setLetterType(key); setResult(null) }}
                      className={`
                        w-full text-left px-4 py-3 rounded-xl border text-sm transition-all duration-150
                        ${letterType === key
                          ? 'bg-sage/10 border-sage/30 text-sage'
                          : 'bg-white/60 border-cream hover:border-sage/20'
                        }
                      `}
                    >
                      <p className="font-medium">{cfg.label}</p>
                      <p className="text-xs mt-0.5 opacity-70 leading-snug">{cfg.description}</p>
                    </button>
                  ))}
                </div>

                <button
                  onClick={generate}
                  disabled={loading}
                  className="btn-primary w-full mt-4"
                >
                  {loading ? 'Generating…' : letterConfig[letterType].cta}
                </button>
              </div>
            )}
          </div>

          {/* Right — Letter Output */}
          <div>

            {/* Idle */}
            {!loading && !result && !error && (
              <div className="card p-12 flex flex-col items-center justify-center text-center h-full min-h-64 animate-fade-in opacity-0">
                <div className="text-5xl mb-4 opacity-30">✉</div>
                <p className="font-display text-xl text-ink/40">Your letter will appear here</p>
                <p className="text-sm text-mist mt-2">Select a profile, debt, and letter type</p>
              </div>
            )}

            {/* Loading */}
            {loading && (
              <div className="card p-12 h-full flex items-center justify-center">
                <Spinner message="Drafting and refining letter…" />
              </div>
            )}

            {/* Error */}
            {error && (
              <div className="card p-6 bg-rust/5 border-rust/20 animate-fade-in opacity-0">
                <p className="text-rust font-mono text-sm">{error}</p>
              </div>
            )}

            {/* Letter result */}
            {result && !loading && (
              <div className="card p-6 animate-fade-in opacity-0">

                {/* Letter meta */}
                <div className="flex items-center justify-between mb-5 pb-4 border-b border-cream">
                  <div>
                    <p className="section-label mb-1">Generated Letter</p>
                    <p className="font-display text-lg font-semibold text-ink">
                      {letterConfig[result.letter_type].label}
                    </p>
                    <p className="text-xs text-mist mt-0.5 font-mono">
                      {result.creditor} · {result.province}
                    </p>
                  </div>
                  <button
                    onClick={copy}
                    className={`btn-ghost text-sm transition-all ${copied ? 'text-sage border-sage/40' : ''}`}
                  >
                    {copied ? '✓ Copied' : 'Copy letter'}
                  </button>
                </div>

                {/* Letter body */}
                <pre className="font-mono text-xs text-slate/80 leading-relaxed whitespace-pre-wrap bg-cream/40 rounded-xl p-5 max-h-[520px] overflow-y-auto">
                  {result.letter}
                </pre>

                {/* Disclaimer */}
                <p className="text-xs text-mist mt-4 leading-relaxed border-t border-cream pt-4">
                  This letter was generated for informational and demo purposes. Review with a
                  licensed Canadian legal professional before sending. Laws vary by province.
                </p>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  )
}