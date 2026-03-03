interface Props {
  message?: string
}

export default function Spinner({ message = 'Analysing…' }: Props) {
  return (
    <div className="flex flex-col items-center justify-center py-16 gap-4 animate-fade-in opacity-0">
      <div className="relative w-10 h-10">
        <div className="absolute inset-0 rounded-full border-2 border-cream" />
        <div className="absolute inset-0 rounded-full border-2 border-t-ink border-r-transparent border-b-transparent border-l-transparent animate-spin" />
      </div>
      <p className="text-sm font-mono text-mist animate-pulse-soft">{message}</p>
    </div>
  )
}