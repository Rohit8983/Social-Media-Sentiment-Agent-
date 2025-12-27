from fastapi import APIRouter, Query
from app.services.emotion_service import detect_emotions

router = APIRouter(tags=["Emotion"])

@router.get("/emotion")
def emotion_analysis(text: str = Query(..., min_length=3)):
    return detect_emotions(text)
