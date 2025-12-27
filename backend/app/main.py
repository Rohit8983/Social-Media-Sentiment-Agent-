from fastapi import FastAPI

from app.api.v1.routes_health import router as health_router
from app.api.v1.routes_ingest import router as ingest_router
from app.api.v1.routes_sentiment import router as sentiment_router
from app.api.v1.routes_emotion import router as emotion_router
from app.api.v1.routes_insight import router as insight_router


app = FastAPI(
    title="Social Sentiment Agent",
    description="Real-time social media sentiment analysis and trend monitoring",
    version="1.0.0"
)

# Register API routers
app.include_router(health_router, prefix="/api/v1")
app.include_router(ingest_router, prefix="/api/v1")
app.include_router(sentiment_router, prefix="/api/v1")
app.include_router(emotion_router, prefix="/api/v1")
app.include_router(insight_router, prefix="/api/v1")

@app.get("/")
def root():
    return {
        "status": "Backend running",
        "service": "Social Sentiment Agent"
    }
