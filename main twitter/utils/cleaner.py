import re

# Tweet cleaning function
def clean_tweet(text):
    """Clean tweet text by removing URLs, mentions, hashtags, emojis, and extra spaces"""
    text = re.sub(r"http\S+", "", text)        # Remove URLs
    text = re.sub(r"@\w+", "", text)           # Remove mentions
    text = re.sub(r"#\w+", "", text)           # Remove hashtags
    text = re.sub(r"[^\w\s]", "", text)        # Remove emojis & symbols
    text = " ".join(text.split())              # Remove extra spaces
    return text