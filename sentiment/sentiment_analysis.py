"""
Sentiment analysis module.
"""

import re

from textblob import TextBlob


def is_valid_text(text):
    """
    Validate whether text looks meaningful.
    """

    words = text.split()

    # Must contain at least 2 words
    if len(words) < 2:
        return False

    # Check if text contains alphabets
    if not re.search(r"[a-zA-Z]", text):
        return False

    # Detect random repeated garbage
    valid_word_count = 0

    for word in words:

        # Word should contain vowels
        if re.search(r"[aeiouAEIOU]", word):

            # Word length check
            if len(word) > 2:
                valid_word_count += 1

    return valid_word_count >= 2


def analyze_sentiment(text):
    """
    Analyze sentiment from user text.
    """

    if not text.strip():
        raise ValueError("Empty text provided")

    if not is_valid_text(text):
        raise ValueError("Enter valid text")

    blob = TextBlob(text)

    polarity = blob.sentiment.polarity

    if polarity > 0:
        sentiment = "Positive"

    elif polarity < 0:
        sentiment = "Negative"

    else:
        sentiment = "Neutral"

    return {
        "sentiment": sentiment,
        "polarity": polarity
    }