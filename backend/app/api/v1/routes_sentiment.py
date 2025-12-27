from fastapi import APIRouter, Query
from app.services.sentiment_service import analyze_sentiment

router = APIRouter(tags=["Sentiment"])

@router.get("/sentiment")
def sentiment_analysis(text: str = Query(..., min_length=3)):
    return analyze_sentiment(text)
