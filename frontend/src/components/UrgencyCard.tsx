import type { UrgencyItem } from '../lib/types'

interface Props {
  item: UrgencyItem
  index: number
}

const config = {
  CRITICAL: {
    badge: 'badge-critical',
    bar: 'bg-rust',
    icon: '⚠',
    bg: 'bg-rust/5 border-rust/15',
  },
  HIGH: {
    badge: 'badge-high',
    bar: 'bg-amber',
    icon: '!',
    bg: 'bg-amber/5 border-amber/15',
  },
  MEDIUM: {
    badge: 'badge-medium',
    bar: 'bg-slate',
    icon: '·',
    bg: 'bg-slate/5 border-slate/15',
  },
}

export default function UrgencyCard({ item, index }: Props) {
  const c = config[item.urgency]

  return (
    <div
      style={{ animationDelay: `${index * 60}ms` }}
      className={`animate-fade-up opacity-0 rounded-xl border p-4 ${c.bg} relative overflow-hidden`}
    >
      {/* Left accent bar */}
      <div className={`absolute left-0 top-0 bottom-0 w-1 ${c.bar}`} />

      <div className="pl-3">
        <div className="flex items-start justify-between gap-3 mb-2">
          <p className="font-body font-semibold text-ink text-sm leading-snug">{item.title}</p>
          <div className="flex items-center gap-2 shrink-0">
            {item.deadline_days !== null && (
              <span className="text-xs font-mono text-mist">
                {item.deadline_days}d
              </span>
            )}
            <span className={c.badge}>{item.urgency}</span>
          </div>
        </div>

        <p className="text-xs text-slate/80 leading-relaxed mb-3">{item.consequence}</p>

        <div className="flex items-start gap-2">
          <span className="text-sage mt-0.5 text-xs">→</span>
          <p className="text-xs font-medium text-sage leading-relaxed">{item.action}</p>
        </div>
      </div>
    </div>
  )
}