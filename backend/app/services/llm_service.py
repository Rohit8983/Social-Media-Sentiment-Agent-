def generate_insight(text: str, sentiment: dict, emotions: dict):
    """
    Generate human-readable insights based on sentiment and emotion signals.
    This simulates an LLM reasoning layer.
    """

    label = sentiment.get("label")
    polarity = sentiment.get("polarity")

    # Identify dominant emotion
    dominant_emotion = max(emotions, key=emotions.get)
    emotion_score = emotions[dominant_emotion]

    # Risk assessment logic
    if dominant_emotion in ["anger", "fear"] and polarity < 0:
        risk_level = "high"
        recommendation = (
            "Immediate attention required. Address concerns publicly, "
            "investigate root cause, and communicate mitigation steps."
        )
    elif dominant_emotion in ["sadness"] and polarity < 0:
        risk_level = "medium"
        recommendation = (
            "User dissatisfaction detected. Improve messaging, support, "
            "or service quality."
        )
    elif dominant_emotion in ["joy"] and polarity > 0:
        risk_level = "low"
        recommendation = (
            "Positive reception observed. Reinforce messaging and "
            "leverage for engagement or marketing."
        )
    else:
        risk_level = "medium"
        recommendation = (
            "Mixed signals detected. Monitor sentiment trends closely."
        )

    return {
        "summary": f"Overall sentiment is {label} with dominant emotion '{dominant_emotion}'.",
        "dominant_emotion": dominant_emotion,
        "emotion_score": round(emotion_score, 4),
        "sentiment_label": label,
        "risk_level": risk_level,
        "recommended_action": recommendation
    }
