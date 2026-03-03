from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from data import PERSONAS
from agents.drafting_agent import run_hardship_letter, run_verification_letter

router = APIRouter()

class DocumentRequest(BaseModel):
    persona_id: str
    debt_id: str

@router.post("/hardship")
async def hardship_letter(payload: DocumentRequest):
    """
    Generate a Canadian hardship / payment arrangement letter.
    """

    persona, debt = _get_persona_and_debt(payload.persona_id, payload.debt_id)

    result = await run_hardship_letter(persona, debt)

    return result


@router.post("/verification")
async def verification_letter(payload: DocumentRequest):
    """
    Generate a Canadian debt verification letter citing provincial law.
    """

    persona, debt = _get_persona_and_debt(payload.persona_id, payload.debt_id)

    result = await run_verification_letter(persona, debt)

    return result

def _get_persona_and_debt(persona_id: str, debt_id: str):
    """
    Resolve persona and debt.
    Raises HTTPException if invalid.
    """

    persona = PERSONAS.get(persona_id)
    if not persona:
        raise HTTPException(
            status_code=404,
            detail=f"Persona '{persona_id}' not found. Available: {list(PERSONAS.keys())}"
        )

    debt = next((d for d in persona["debts"] if d["id"] == debt_id), None)
    if not debt:
        debt_ids = [d["id"] for d in persona["debts"]]
        raise HTTPException(
            status_code=404,
            detail=f"Debt '{debt_id}' not found for {persona_id}. Available: {debt_ids}"
        )

    return persona, debt