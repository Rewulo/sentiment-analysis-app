# backend/app.py
from flask import Flask, request, jsonify
from gensim.models.doc2vec import Doc2Vec
from tensorflow.keras.models import load_model
import spacy
import numpy as np
import re
import string

# Load models
nlp = spacy.load("en_core_web_sm")
d2v_model = Doc2Vec.load("models/doc2vec_model.model")
sentiment_model = load_model("models/bilstm_model.keras")

# Define emoji pattern for text cleaning
EMOJI_PATTERN = re.compile("["  # Emoji pattern...
    u"\U0001F600-\U0001F64F"
    u"\U0001F300-\U0001F5FF"
    u"\U0001F680-\U0001F6FF"
    u"\U0001F1E0-\U0001F1FF"
    "]+", flags=re.UNICODE)

def clean_text(text):
    text = EMOJI_PATTERN.sub(r'', text)  # Remove emojis
    text = text.lower()
    text = re.sub(r"http\S+|www\S+", "", text)  # Remove URLs
    text = re.sub(f"[{string.punctuation}]", "", text)  # Remove punctuation
    text = re.sub(r"\d+", "", text)  # Remove digits
    doc = nlp(text)
    # Lemmatize and remove stopwords
    return " ".join([token.lemma_ for token in doc if not token.is_stop])

def predict_sentiment(text):
    cleaned = clean_text(text)
    vector = d2v_model.infer_vector(cleaned.split()).reshape(1, -1)
    prediction = sentiment_model.predict(vector)
    return ["Positive", "Neutral", "Negative"][np.argmax(prediction)]

app = Flask(__name__)

@app.route('/predict', methods=['POST'])
def predict():
    text = request.json.get('text')
    sentiment = predict_sentiment(text)
    return jsonify({'sentiment': sentiment})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
