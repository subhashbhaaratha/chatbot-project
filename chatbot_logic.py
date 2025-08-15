import json
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from textblob import TextBlob

# Load FAQ and generate response
def get_response(user_input):
    user_input = user_input.lower()

    # Load from JSON
    try:
        with open('data/faq.json', 'r') as f:
            faq_data = json.load(f)

        for question, answer in faq_data.items():
            if question.lower() == user_input:
                return answer
    except FileNotFoundError:
        print("FAQ file not found.")

    # Fallbacks
    known = {
        "hello": "Hi! How can I assist you today?",
        "admission": "For admission queries, visit the university portal.",
        "deadline": "Assignment deadlines are listed in your student dashboard."
    }

    for keyword in known:
        if keyword in user_input:
            return known[keyword]

    return "Sorry, I didn’t understand that. Can you rephrase it?"

# ---  ADD THIS FUNCTION ---
def analyze_sentiment(text):
    analyzer = SentimentIntensityAnalyzer()
    vader_score = analyzer.polarity_scores(text)['compound']

    blob = TextBlob(text)
    blob_score = blob.sentiment.polarity

    return vader_score, blob_score
