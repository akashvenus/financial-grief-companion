from typing import TypedDict, Optional, Annotated, List
import operator

from langgraph.graph import StateGraph, END
from langchain_core.messages import HumanMessage, SystemMessage

from llm import get_llm
from data import CANADIAN_REFERENCE

class DraftingState(TypedDict):
    persona: dict
    debt: dict
    letter_type: str        
    draft: Optional[str]
    refined: Optional[str]
    errors: Annotated[List[str], operator.add]

HARDSHIP_SYSTEM_PROMPT = """You are a Canadian financial counsellor writing a hardship letter.
Always use the REAL client details provided. Never use placeholders like [Name] or [Address].

Write a professional, empathetic COMPLETE hardship letter from greeting to signature, to a Canadian creditor requesting a payment arrangement or temporary forbearance. Never cut off mid-sentence.

The letter must:
- Be addressed formally to the creditor's collections or customer service department
- Open with a clear statement of hardship (reason, duration)
- State the current debt amount and how many months behind
- Propose a specific, realistic payment plan (e.g. reduced monthly payments for 6 months)
- Reference the client's good faith and intention to repay
- Reference applicable Canadian consumer protection context where relevant
- Close with a request for written confirmation of any arrangement
- Be under 300 words

Return ONLY the letter text. No explanation, no markdown, no subject line."""

VERIFICATION_SYSTEM_PROMPT = """You are a Canadian consumer rights advocate writing a debt verification letter.
Always use the REAL client details provided. Never use placeholders like [Name] or [Address].

Write a COMPLETE formal debt verification letter from greeting to signature, citing the appropriate provincial collection agency legislation. Never cut off mid-sentence.

The letter must:
- Be addressed to the collection agency or creditor
- Cite the correct provincial collection law for the person's province
- Demand: original creditor name, full amount breakdown (principal + fees + interest), 
  proof of the collector's provincial licence number, and a copy of the original signed agreement
- Invoke the person's right to cease collection contact until verification is provided
- State that any continued contact without verification may be reported to the provincial consumer protection office
- Be firm, professional, and under 250 words

Return ONLY the letter text. No explanation, no markdown, no subject line."""

REFINEMENT_SYSTEM_PROMPT = """You are a Canadian legal writing editor.

Review this draft letter and improve it for:
1. Tone — professional but human, not aggressive
2. Accuracy — ensure all Canadian legal references are correct for the province mentioned
3. Clarity — plain language, no jargon
4. Completeness — ensure nothing critical is missing

Return ONLY the improved letter text. Do not add explanations or commentary."""

async def draft_letter(state: DraftingState) -> dict:
    """Node 1: Generate the initial letter draft."""
    try:
        llm = get_llm(temperature=0.4)
        p = state["persona"]
        d = state["debt"]
        ref = CANADIAN_REFERENCE

        province_law = ref["collection_laws_by_province"].get(
            p["province"], "applicable provincial consumer protection legislation"
        )
        sol_years = ref["statute_of_limitations"].get(p["province"], 2)

        context = f"""
Client Name: {p['name']}
Province: {p['province']}
Provincial Collection Law: {province_law}
Debt Statute of Limitations ({p['province']}): {sol_years} years from last payment

Crisis Type: {p['crisis_type']}
Creditor: {d['creditor']}
Debt Type: {d['type'].replace('_', ' ').title()}
Amount Owed: ${d['amount']:,} CAD
Months Behind: {d['months_behind']}
Monthly Income: ${p['monthly_income']:,} CAD
Monthly Expenses: ${p['monthly_expenses']:,} CAD
Monthly Deficit: ${p['monthly_expenses'] - p['monthly_income']:,} CAD
Background: {p.get('notes', '')}
"""

        prompt = HARDSHIP_SYSTEM_PROMPT if state["letter_type"] == "hardship" else VERIFICATION_SYSTEM_PROMPT

        response = await llm.ainvoke([
            SystemMessage(content=prompt),
            HumanMessage(content=f"""
Using the REAL details below, write the complete letter now.
Do NOT use placeholders like [Your Name] or [Address].
Fill in every field with the actual values provided.

{context}

Write the full letter using these exact details.
""")
        ])


        return {"draft": response.content}

    except Exception as e:
        return {"draft": None, "errors": [f"Draft generation failed: {str(e)}"]}


async def refine_letter(state: DraftingState) -> dict:
    """Node 2: Refine and polish the draft."""
    try:
        if not state.get("draft"):
            return {"refined": None, "errors": ["No draft to refine"]}

        llm = get_llm(temperature=0.1)
        p = state["persona"]

        response = await llm.ainvoke([
            SystemMessage(content=REFINEMENT_SYSTEM_PROMPT),
            HumanMessage(content=f"Province: {p['province']}\n\nDraft letter:\n\n{state['draft']}")
        ])

        return {"refined": response.content}

    except Exception as e:
        return {"refined": state.get("draft"), "errors": [f"Refinement failed (using draft): {str(e)}"]}

def build_drafting_graph():
    graph = StateGraph(DraftingState)
    graph.add_node("draft_letter",  draft_letter)
    graph.add_node("refine_letter", refine_letter)
    graph.set_entry_point("draft_letter")
    graph.add_edge("draft_letter", "refine_letter")
    graph.add_edge("refine_letter", END)
    return graph.compile()

drafting_graph = build_drafting_graph()

async def run_hardship_letter(persona: dict, debt: dict) -> dict:
    """Generate a hardship/payment arrangement letter."""
    return await _run_drafting(persona, debt, "hardship")

async def run_verification_letter(persona: dict, debt: dict) -> dict:
    """Generate a Canadian debt verification letter."""
    return await _run_drafting(persona, debt, "verification")

async def _run_drafting(persona: dict, debt: dict, letter_type: str) -> dict:
    final = await drafting_graph.ainvoke({
        "persona":     persona,
        "debt":        debt,
        "letter_type": letter_type,
        "draft":       None,
        "refined":     None,
        "errors":      []
    })

    return {
        "letter":      final.get("refined") or final.get("draft"),
        "letter_type": letter_type,
        "creditor":    debt["creditor"],
        "province":    persona["province"],
        "errors":      final.get("errors", [])
    }