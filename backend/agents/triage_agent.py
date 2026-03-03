import json
from typing import TypedDict, List, Optional, Annotated
import operator

from langgraph.graph import StateGraph, END
from langchain_core.messages import HumanMessage, SystemMessage

from llm import get_llm
from data import CANADIAN_REFERENCE


# ── State ──────────────────────────────────────────────────────────────────────

class TriageState(TypedDict):
    persona: dict
    urgency_items: Optional[list]
    predatory_warnings: Optional[list]
    overall_severity: Optional[str]
    errors: Annotated[List[str], operator.add]


# ── Prompts ────────────────────────────────────────────────────────────────────

TRIAGE_SYSTEM_PROMPT = """You are a Canadian financial crisis triage specialist.

Analyze the person's situation and classify every debt and legal notice by urgency.

Return a JSON object with exactly this structure:
{
  "urgency_items": [
    {
      "urgency": "CRITICAL | HIGH | MEDIUM",
      "title": "short label (e.g. Hydro One Shutoff Warning)",
      "consequence": "plain English — what happens if this is ignored",
      "action": "one concrete next step the person can take today",
      "deadline_days": number or null
    }
  ],
  "overall_severity": "CRITICAL | HIGH | MEDIUM"
}

Urgency rules:
- CRITICAL: Action needed within 7 days — utility shutoff, eviction court date, collections lawsuit response, wage garnishment
- HIGH: Action needed within 30 days — mortgage arrears notice, collections letter with deadline, EI expiry
- MEDIUM: Action needed within 90 days — general overdue accounts, credit score impact, account closure risk

Canadian rules to apply:
- Reference Credit Counselling Canada and Licensed Insolvency Trustees (LITs), never American agencies
- Mortgage arrears in Canada: lender can begin power of sale after 15 days notice (Ontario) or 3 months (BC)
- Wage garnishment in Canada requires a court order first — flag if one is threatened
- Utility companies in Canada must give written notice before disconnection

Respond ONLY with valid JSON. No markdown, no explanation."""

PREDATORY_SYSTEM_PROMPT = """You are a Canadian consumer protection specialist.

Review the debts listed and identify any predatory lending. Return a JSON array:
[
  {
    "creditor": "creditor name",
    "debt_type": "type of debt",
    "warning": "plain English explanation of why this is predatory or high-risk",
    "safer_alternative": "one specific Canadian alternative"
  }
]

Canadian thresholds:
- Criminal interest rate cap: 35% APR as of January 1 2025 (Criminal Code s.347)
- Payday loan federal cap: $14 per $100 borrowed (approx 365% APR) — still predatory despite being legal
- Any rollover fees, mandatory bank account access, or upfront fees are red flags
- Debt settlement companies charging upfront fees are illegal in most provinces

If no predatory debts exist, return an empty array [].
Respond ONLY with valid JSON. No markdown."""


# ── Nodes ──────────────────────────────────────────────────────────────────────

async def classify_urgency(state: TriageState) -> dict:
    """Node 1: Classify all debts and notices by urgency level."""
    try:
        llm = get_llm(temperature=0.1)
        p = state["persona"]

        payload = {
            "name": p["name"],
            "province": p["province"],
            "monthly_income": p["monthly_income"],
            "monthly_expenses": p["monthly_expenses"],
            "monthly_deficit": p["monthly_expenses"] - p["monthly_income"],
            "debts": p["debts"],
            "legal_notices": p["legal_notices"],
            "notes": p.get("notes", "")
        }

        response = await llm.ainvoke([
            SystemMessage(content=TRIAGE_SYSTEM_PROMPT),
            HumanMessage(content=f"Triage this Canadian's situation:\n\n{json.dumps(payload, indent=2)}")
        ])


        result = _parse_json(response.content)
        raw_severity = result.get("overall_severity", "MEDIUM")
        severity = raw_severity.upper() if isinstance(raw_severity, str) else "MEDIUM"
        return {
            "urgency_items":   result.get("urgency_items", []),
            "overall_severity": severity
        }

    except Exception as e:
        return {"errors": [f"Urgency classification failed: {str(e)}"]}


async def flag_predatory_debt(state: TriageState) -> dict:
    """Node 2: Identify any predatory loans using Canadian thresholds."""
    try:
        llm = get_llm(temperature=0.1)
        p = state["persona"]
        ref = CANADIAN_REFERENCE

        # Pre-filter: only send debts that might be predatory to save tokens
        risky_debts = [
            d for d in p.get("debts", [])
            if d["type"] in ("payday_loan", "personal_loan", "line_of_credit")
            or (d.get("apr") and d["apr"] > ref["criminal_interest_rate_apr"])
        ]

        if not risky_debts:
            return {"predatory_warnings": []}

        payload = {
            "province": p["province"],
            "debts_to_review": risky_debts,
            "canadian_criminal_rate_apr": ref["criminal_interest_rate_apr"],
            "payday_cap_per_100": ref["payday_loan_cap_per_100"],
            "safer_alternatives": ref["safer_alternatives"]
        }

        response = await llm.ainvoke([
            SystemMessage(content=PREDATORY_SYSTEM_PROMPT),
            HumanMessage(content=f"Review these debts:\n\n{json.dumps(payload, indent=2)}")
        ])

        return {"predatory_warnings": _parse_json(response.content)}

    except Exception as e:
        return {"predatory_warnings": [], "errors": [f"Predatory check failed: {str(e)}"]}


# ── Graph ──────────────────────────────────────────────────────────────────────

def build_triage_graph():
    graph = StateGraph(TriageState)
    graph.add_node("classify_urgency",    classify_urgency)
    graph.add_node("flag_predatory_debt", flag_predatory_debt)
    graph.set_entry_point("classify_urgency")
    graph.add_edge("classify_urgency", "flag_predatory_debt")
    graph.add_edge("flag_predatory_debt", END)
    return graph.compile()

triage_graph = build_triage_graph()


# ── Public Entry Point ─────────────────────────────────────────────────────────

async def run_triage(persona: dict) -> dict:
    """Run the full triage pipeline for a persona. Returns structured result."""
    print("=== run_triage called ===")
    final = await triage_graph.ainvoke({
        "persona":           persona,
        "urgency_items":     None,
        "predatory_warnings": None,
        "overall_severity":  None,
        "errors":            []
    })

    # Sort urgency items: CRITICAL first, then HIGH, then MEDIUM
    order = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2}
    items = final.get("urgency_items") or []
    items.sort(key=lambda x: order.get(x.get("urgency", "MEDIUM"), 2))

    return {
        "overall_severity":   final.get("overall_severity"),
        "urgency_items":      items,
        "predatory_warnings": final.get("predatory_warnings", []),
        "errors":             final.get("errors", [])
    }


# ── Helper ─────────────────────────────────────────────────────────────────────

def _parse_json(text: str):
    text = text.strip().lstrip("```json").lstrip("```").rstrip("```").strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        for start, end in [('{', '}'), ('[', ']')]:
            s, e = text.find(start), text.rfind(end) + 1
            if s != -1:
                try:
                    return json.loads(text[s:e])
                except:
                    pass
        return {} 