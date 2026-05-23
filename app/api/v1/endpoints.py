from fastapi import APIRouter

router = APIRouter()

@router.get("/health", summary="Health check")
async def health():
    return {"status": "ok"}

@router.get("/check", summary="Check by EAN")
async def check(ean: str):
    return {"ean": ean, "status": "ok"}
