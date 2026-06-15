from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from utils.cleaner import clean_tweet
from config.settings import POSITIVE_WORDS, NEGATIVE_WORDS

# Initialize sentiment analyzer
analyzer = SentimentIntensityAnalyzer()

# Enhanced sentiment analysis with keyword boosting
def analyze_sentiment(text, clean=True):
    """Analyze sentiment with VADER and keyword boosting"""
    if not text:
        return "Neutral"
    
    # Clean tweet text if requested
    if clean:
        text = clean_tweet(text)
    
    score = analyzer.polarity_scores(text)["compound"]
    text_lower = text.lower()
    
    # Boost for positive words
    for w in POSITIVE_WORDS:
        if w in text_lower:
            score += 0.1
    
    # Boost for negative words
    for w in NEGATIVE_WORDS:
        if w in text_lower:
            score -= 0.1
    
    # Clamp score between -1 and 1
    score = max(-1.0, min(1.0, score))
    
    if score > 0.05:
        return "Positive"
    elif score < -0.05:
        return "Negative"
    else:
        return "Neutral"