from fastapi import FastAPI
from app.api.v1 import endpoints

app = FastAPI(title="Chez Mon Libraire API")

app.include_router(endpoints.router, prefix="/api/v1", tags=["v1"])

@app.get("/")
async def root():
    return {"message": "Bienvenue sur Chez Mon Libraire API"}
