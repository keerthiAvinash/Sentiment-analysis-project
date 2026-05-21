from sentiment.sentiment_analysis import analyze_sentiment


def test_positive_sentiment():
    result = analyze_sentiment("I love this product")
    assert result["sentiment"] == "Positive"


def test_negative_sentiment():
    result = analyze_sentiment("I hate this service")
    assert result["sentiment"] == "Negative"


def test_neutral_sentiment():
    result = analyze_sentiment("This is a pen")
    assert result["sentiment"] == "Neutral"