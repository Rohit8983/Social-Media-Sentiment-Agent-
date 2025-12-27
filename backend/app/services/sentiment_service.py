from textblob import TextBlob
from app.utils.text_cleaner import clean_text

def analyze_sentiment(text: str):
    cleaned_text = clean_text(text)

    blob = TextBlob(cleaned_text)
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity

    if polarity > 0:
        label = "positive"
    elif polarity < 0:
        label = "negative"
    else:
        label = "neutral"

    return {
        "original_text": text,
        "cleaned_text": cleaned_text,
        "polarity": polarity,
        "subjectivity": subjectivity,
        "label": label
    }
