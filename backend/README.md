# Financial Grief Companion — Backend

Two use cases. Canadian data throughout.

## Structure

```
fgc-backend/
├── app.py                     ← Flask entry point
├── llm.py                     ← Shared Gemini VertexAI initializer
├── data.py                    ← Canadian personas + reference data
├── requirements.txt
├── .env
├── agents/
│   ├── triage_agent.py        ← Use Case 1: Urgency triage + predatory debt detection
│   └── drafting_agent.py      ← Use Case 2: Hardship & verification letter generation
└── routes/
    ├── personas.py            ← Demo persona listing
    ├── triage.py              ← Triage endpoints
    └── documents.py           ← Document drafting endpoints
```

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env 
uvicorn app:app --host 0.0.0.0 --port 5000 --reload
```

You need to create an API for Gemini and store it in the .env as I am using gemini-2.5-flash-lite.
Refer to the folder structure above to see where to place the .env

## Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/health` | Health check |
| GET | `/api/personas/` | List all demo personas |
| GET | `/api/personas/:id` | Full persona data |
| GET | `/api/triage/:persona_id` | **Use Case 1** — Run triage pipeline |
| POST | `/api/documents/hardship` | **Use Case 2** — Hardship letter |
| POST | `/api/documents/verification` | **Use Case 2** — Debt verification letter |

## Quick Demo

```bash
# Use Case 1 — Triage
GET /api/triage/james        # Most severe — eviction + garnishment + predatory loan

# Use Case 2 — Documents
POST /api/documents/hardship
{ "persona_id": "maria", "debt_id": "d1" }   # Hardship letter to TD Bank

POST /api/documents/verification
{ "persona_id": "james", "debt_id": "d2" }   # Verification letter re: Scotiabank
```

## LangGraph Pipelines

**Triage (2 nodes):**
```
[Classify Urgency] → [Flag Predatory Debt] → END
```

**Document Drafting (2 nodes):**
```
[Draft Letter] → [Refine Letter] → END
```

## Canadian Context Baked In
- Statute of limitations: 2 yrs (ON/BC/AB), 3 yrs (QC), up to 6 yrs (NL/PEI)
- Criminal interest rate cap: 35% APR (Jan 1 2025)
- Payday loan cap: $14 per $100 borrowed
- Provincial collection laws: CDSSA (ON), BPCPA (BC), FTA (AB), CPA (QC)
- Insolvency: BIA — consumer proposals + bankruptcy, not Chapter 7/13
- Resources: Credit Counselling Canada, LIT, 211 Canada, FCAC