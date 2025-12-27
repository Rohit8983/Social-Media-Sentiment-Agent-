from fastapi import APIRouter, Query
from app.services.twitter_service import fetch_tweets

router = APIRouter(tags=["Ingestion"])

@router.get("/ingest/twitter")
def ingest_twitter(
    query: str = Query(..., description="Search keyword"),
    limit: int = 10
):
    tweets = fetch_tweets(query, limit)
    return {
        "platform": "twitter",
        "count": len(tweets),
        "data": tweets
    }
