from fastapi import APIRouter, Query
from app.services.sentiment_service import analyze_sentiment
from app.services.emotion_service import detect_emotions
from app.services.llm_service import generate_insight

router = APIRouter(tags=["Insight"])

@router.get("/insight")
def insight_engine(text: str = Query(..., min_length=3)):
    sentiment = analyze_sentiment(text)
    emotions = detect_emotions(text)

    insight = generate_insight(
        text=text,
        sentiment=sentiment,
        emotions=emotions
    )

    return {
        "text": text,
        "sentiment": sentiment,
        "emotions": emotions,
        "insight": insight
    }
