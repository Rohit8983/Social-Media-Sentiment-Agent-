import os
import requests
from dotenv import load_dotenv

load_dotenv()

RAPIDAPI_KEY = os.getenv("RAPIDAPI_KEY")
RAPIDAPI_HOST = os.getenv("RAPIDAPI_HOST")

def fetch_tweets(query: str, limit: int = 10):
    url = "https://" + RAPIDAPI_HOST + "/search"

    headers = {
        "X-RapidAPI-Key": RAPIDAPI_KEY,
        "X-RapidAPI-Host": RAPIDAPI_HOST
    }

    params = {
        "query": query,
        "limit": limit
    }

    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()

    data = response.json()

    tweets = []
    for item in data.get("results", []):
        tweets.append({
            "id": item.get("id"),
            "text": item.get("text"),
            "author": item.get("user", {}).get("username"),
            "created_at": item.get("created_at"),
            "retweets": item.get("retweet_count"),
            "likes": item.get("favorite_count"),
        })

    return tweets
