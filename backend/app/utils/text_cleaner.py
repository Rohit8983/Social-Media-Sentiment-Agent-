import re
import emoji

def clean_text(text: str) -> str:
    """
    Normalize noisy social media text.
    """
    # Lowercase
    text = text.lower()

    # Remove URLs
    text = re.sub(r"http\S+|www\S+", "", text)

    # Remove mentions and hashtags
    text = re.sub(r"@\w+|#\w+", "", text)

    # Remove emojis
    text = emoji.replace_emoji(text, replace="")

    # Remove non-alphanumeric characters
    text = re.sub(r"[^a-z0-9\s]", "", text)

    # Normalize whitespace
    text = re.sub(r"\s+", " ", text).strip()

    return text
