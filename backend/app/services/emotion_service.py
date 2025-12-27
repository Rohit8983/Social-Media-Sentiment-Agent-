from transformers import pipeline

# Load model once at startup (important for performance)
emotion_classifier = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base",
    return_all_scores=True
)

def detect_emotions(text: str):
    """
    Detect emotions from text using a transformer model.
    Returns normalized emotion scores.
    """
    results = emotion_classifier(text)[0]

    emotions = {}
    for item in results:
        emotions[item["label"].lower()] = round(item["score"], 4)

    return emotions
