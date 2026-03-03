from fastapi import APIRouter, HTTPException
from data import PERSONAS
from agents.triage_agent import run_triage

router = APIRouter()


@router.get("/{persona_id}")
async def triage_persona(persona_id: str):
    """
    Run full triage pipeline for a demo persona.

    GET /api/triage/maria
    GET /api/triage/james
    GET /api/triage/priya
    """

    persona = PERSONAS.get(persona_id)

    if not persona:
        raise HTTPException(
            status_code=404,
            detail={
                "error": f"Persona '{persona_id}' not found.",
                "available": list(PERSONAS.keys())
            }
        )

    # 🔥 IMPORTANT:
    # If run_triage is synchronous, run in threadpool
    result = await run_triage(persona)

    return {
        "persona_id": persona_id,
        "persona_name": persona["name"],
        "province": persona["province"],
        "crisis_type": persona["crisis_type"],
        "monthly_deficit": persona["monthly_expenses"] - persona["monthly_income"],
        "overall_severity": result["overall_severity"],
        "urgency_items": result["urgency_items"],
        "predatory_warnings": result["predatory_warnings"],
        "errors": result["errors"]
    }