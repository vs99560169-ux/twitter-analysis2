import requests
from config.settings import API_KEY

def fetch_tweets(keyword, cursor=None):
    url = "https://twitter-api45.p.rapidapi.com/search.php"
    headers = {
        "x-rapidapi-host": "twitter-api45.p.rapidapi.com",
        "x-rapidapi-key": API_KEY
    }
    
    # Build query with cursor if available
    querystring = {
        "query": keyword,
        "search_type": "Latest"
    }
    if cursor:
        querystring["cursor"] = cursor
    
    response = requests.get(url, headers=headers, params=querystring)
    return response.json()