export interface Debt {
  id: string
  creditor: string
  type: string
  amount: number
  months_behind: number
  apr?: number | null
}

export interface LegalNotice {
  type: string
  creditor: string
  days_until_deadline: number
}

export interface Persona {
  id: string
  name: string
  age: number
  province: string
  crisis_type: string
  monthly_income: number
  monthly_expenses: number
  monthly_deficit: number
  total_debt: number
  household_size: number
  has_children: boolean
  employment: string
  debts: Debt[]
  legal_notices?: LegalNotice[]
  benefits_received: string[]
  notes?: string
}

export interface UrgencyItem {
  urgency: 'CRITICAL' | 'HIGH' | 'MEDIUM'
  title: string
  consequence: string
  action: string
  deadline_days: number | null
}

export interface PredatoryWarning {
  creditor: string
  debt_type: string
  warning: string
  safer_alternative: string
}

export interface TriageResult {
  persona_id: string
  persona_name: string
  province: string
  crisis_type: string
  monthly_deficit: number
  overall_severity: 'CRITICAL' | 'HIGH' | 'MEDIUM'
  urgency_items: UrgencyItem[]
  predatory_warnings: PredatoryWarning[]
  errors: string[]
}

export interface DraftResult {
  letter: string
  letter_type: 'hardship' | 'verification'
  creditor: string
  province: string
  errors: string[]
}