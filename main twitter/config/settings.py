import streamlit as st

# Security fix: API key from secrets
API_KEY = st.secrets["RAPIDAPI_KEY"]

# Keyword boosting lists
POSITIVE_WORDS = ["good", "great", "excellent", "amazing", "awesome", "fantastic",
                  "love", "best", "super", "nice", "brilliant", "happy", "win", "success"]
NEGATIVE_WORDS = ["bad", "worst", "terrible", "awful", "hate", "poor", "sad",
                  "loss", "fail", "angry", "disappointed", "useless"]