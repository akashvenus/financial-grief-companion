import { NavLink } from 'react-router'

export default function Nav() {
  const linkClass = ({ isActive }: { isActive: boolean }) =>
    `text-sm font-medium transition-all duration-150 px-4 py-2 rounded-lg
     ${isActive
       ? 'bg-ink text-paper'
       : 'text-slate hover:text-ink hover:bg-ink/5'
     }`

  return (
    <nav className="sticky top-0 z-50 bg-paper/80 backdrop-blur-md border-b border-cream">
      <div className="max-w-6xl mx-auto px-6 h-16 flex items-center justify-between">

        <div className="flex items-center gap-3">
          <div className="w-7 h-7 bg-ink rounded-lg flex items-center justify-center">
            <span className="text-paper text-xs font-mono font-bold">FC</span>
          </div>
          <div>
            <p className="font-display font-semibold text-ink text-sm leading-none">
              Financial Companion
            </p>
            <p className="text-xs text-mist font-mono leading-none mt-0.5">Canadian Edition</p>
          </div>
        </div>

        <div className="flex items-center gap-1">
          <NavLink to="/triage"    className={linkClass}>Triage</NavLink>
          <NavLink to="/documents" className={linkClass}>Documents</NavLink>
        </div>

      </div>
    </nav>
  )
}