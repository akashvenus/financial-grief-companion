from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()

def create_app() -> FastAPI:
    app = FastAPI(
        title="Financial Grief Companion — Canadian Edition",
        version="1.0.0"
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=[
            "http://localhost:3000",
            "http://localhost:5173"
        ],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    from routes.personas import router as personas_router
    from routes.triage import router as triage_router
    from routes.documents import router as documents_router

    app.include_router(personas_router, prefix="/api/personas")
    app.include_router(triage_router, prefix="/api/triage")
    app.include_router(documents_router, prefix="/api/documents")

    @app.get("/api/health")
    async def health():
        return {
            "status": "ok",
            "service": "Financial Grief Companion — Canadian Edition",
            "use_cases": ["triage", "document_drafting"]
        }

    return app


app = create_app()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=5000, reload=True)