from fastapi import APIRouter, UploadFile, File
from app.services.image_service import process_image
from app.schemas.analyze_schema import AnalyzeResponse

router = APIRouter()

@router.post("/analyze", response_model=AnalyzeResponse)
async def analyze_image(file: UploadFile = File(...)):
    result = await process_image(file)
    return result