from fastapi import APIRouter
from app.services.recommendation_service import generate_outfits

router = APIRouter()

@router.get("/recommend")
def get_recommendations():
    outfits = generate_outfits()
    return {"outfits": outfits}