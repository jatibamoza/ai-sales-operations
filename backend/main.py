"""FastAPI application entry point for the AI-Powered Sales Operations System."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers import listings_router, processing_router, salesforce_router, sync_router

app = FastAPI(
    title="AI-Powered Sales Operations",
    description="Intelligent lead matching, analysis, and routing for commercial property brokerage",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(salesforce_router)
app.include_router(processing_router)
app.include_router(sync_router)
app.include_router(listings_router)


@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "ai-sales-operations"}
