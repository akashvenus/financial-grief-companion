from fastapi import APIRouter, HTTPException
from data import PERSONAS

router = APIRouter()


@router.get("/")
async def list_personas():
    """
    Return all demo personas with a summary for the frontend dropdown.

    GET /api/personas/
    """
    summaries = []

    for p in PERSONAS.values():
        total_debt = sum(d["amount"] for d in p["debts"])

        summaries.append({
            "id": p["id"],
            "name": p["name"],
            "age": p["age"],
            "province": p["province"],
            "crisis_type": p["crisis_type"],
            "total_debt": total_debt,
            "monthly_deficit": p["monthly_expenses"] - p["monthly_income"],
            "debts": p["debts"],
        })

    return summaries


@router.get("/{persona_id}")
async def get_persona(persona_id: str):
    """
    Return full persona data including debts and legal notices.

    GET /api/personas/maria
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

    return persona