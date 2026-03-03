import type { Persona } from '../lib/types'

interface Props {
  personas: Persona[]
  selected: Persona | null
  onSelect: (p: Persona) => void
}

const crisisColour: Record<string, string> = {
  'Divorce':           'text-rust',
  'Job Loss':          'text-amber',
  'Business Collapse': 'text-slate',
}

export default function PersonaSelector({ personas, selected, onSelect }: Props) {
  return (
    <div className="space-y-3">
      <p className="section-label">Select a demo profile</p>
      <div className="grid grid-cols-1 gap-3">
        {personas.map((p, i) => {
          const isSelected = selected?.id === p.id
          return (
            <button
              key={p.id}
              onClick={() => onSelect(p)}
              style={{ animationDelay: `${i * 80}ms` }}
              className={`
                animate-fade-up opacity-0 text-left p-4 rounded-2xl border transition-all duration-200
                ${isSelected
                  ? 'bg-ink text-paper border-ink shadow-lg scale-[1.01]'
                  : 'bg-white/60 border-cream hover:border-ink/30 hover:shadow-md'
                }
              `}
            >
              <div className="flex items-start justify-between gap-3">
                <div>
                  <p className={`font-display font-semibold text-base ${isSelected ? 'text-paper' : 'text-ink'}`}>
                    {p.name}
                  </p>
                  <p className={`text-xs mt-0.5 font-mono ${isSelected ? 'text-paper/60' : 'text-mist'}`}>
                    {p.age} · {p.province}
                  </p>
                </div>
                <span className={`text-xs font-mono font-medium mt-0.5 ${isSelected ? 'text-paper/70' : crisisColour[p.crisis_type] ?? 'text-slate'}`}>
                  {p.crisis_type}
                </span>
              </div>

              <div className={`mt-3 pt-3 border-t flex gap-4 text-xs ${isSelected ? 'border-paper/10' : 'border-cream'}`}>
                <div>
                  <span className={isSelected ? 'text-paper/50' : 'text-mist'}>Total debt </span>
                  <span className={`font-mono font-medium ${isSelected ? 'text-paper' : 'text-ink'}`}>
                    ${p.total_debt.toLocaleString()} CAD
                  </span>
                </div>
                <div>
                  <span className={isSelected ? 'text-paper/50' : 'text-mist'}>Monthly deficit </span>
                  <span className={`font-mono font-medium ${isSelected ? 'text-rust' : 'text-rust'}`}>
                    −${p.monthly_deficit.toLocaleString()}
                  </span>
                </div>
              </div>
            </button>
          )
        })}
      </div>
    </div>
  )
}