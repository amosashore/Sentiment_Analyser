from flask import Flask, render_template, request
import re

app = Flask(__name__)

def analyze_sentiment(text):
    """
    Analyzes the sentiment of the given text based on positive and negative word counts.
    Returns sentiment classification and confidence score.
    """
    if not text or not text.strip():
        return 'Neutral', 0
    
    positive_words = [
        "good", "happy", "great", "awesome", "fantastic", "love", "excellent",
        "wonderful", "amazing", "perfect", "brilliant", "beautiful", "nice",
        "best", "enjoy", "delightful", "pleasant", "positive", "excited"
    ]
    negative_words = [
        "bad", "sad", "terrible", "horrible", "hate", "worst", "awful",
        "disappointing", "poor", "negative", "angry", "upset", "frustrated",
        "annoyed", "disgusting", "useless", "pathetic", "miserable"
    ]

    # Convert to lowercase and split into words
    text_lower = text.lower()
    words = re.findall(r'\b\w+\b', text_lower)
    
    # Count positive and negative words
    positive_score = sum(1 for word in words if word in positive_words)
    negative_score = sum(1 for word in words if word in negative_words)
    
    # Calculate total sentiment words and confidence
    total_sentiment_words = positive_score + negative_score
    
    if total_sentiment_words > 0:
        confidence = round((max(positive_score, negative_score) / total_sentiment_words) * 100)
    else:
        confidence = 0
    
    # Determine sentiment
    if positive_score > negative_score:
        sentiment = 'Positive'
    elif negative_score > positive_score:
        sentiment = 'Negative'
    else:
        sentiment = 'Neutral'
    
    return sentiment, confidence
    
@app.route('/', methods=['GET', 'POST'])
def home():
    sentiment = None
    confidence = None
    user_text = ''
    
    if request.method == "POST":
        user_text = request.form.get('text', '').strip()
        if user_text:
            sentiment, confidence = analyze_sentiment(user_text)
    
    return render_template('index.html', 
                         sentiment=sentiment, 
                         confidence=confidence,
                         user_text=user_text)

if __name__ == '__main__':
    app.run(debug=True)
