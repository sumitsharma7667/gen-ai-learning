import re
from pathlib import Path

import numpy as np
import streamlit as st
from tensorflow.keras.datasets import imdb
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences

VOCAB_SIZE = 10000
MAXLEN = 200
INDEX_FROM = 3
# Model file sits next to app.py; works no matter which folder Streamlit is started from
MODEL_PATH = Path(__file__).parent / "simple_rnn_imdb.keras"

st.set_page_config(page_title="Movie Review Sentiment (SimpleRNN)", layout="centered")
st.title("Movie Review Sentiment Analyzer")
st.write("Apna movie review likhein aur check karein ki sentiment **Positive** hai ya **Negative**.")

@st.cache_resource
def load_sentiment_model():
    model = load_model(MODEL_PATH)
    word_index = imdb.get_word_index()
    return model, word_index

model, word_index = load_sentiment_model()

def encode_review(text: str) -> np.ndarray:
    # IMDB training data has no punctuation, so "amazing," must become "amazing"
    words = re.findall(r"[a-z0-9']+", text.lower())
    encoded = [
        (word_index[w] + INDEX_FROM)
        if (w in word_index and (word_index[w] + INDEX_FROM) < VOCAB_SIZE)
        else 2
        for w in words
    ]
    return pad_sequences([encoded], maxlen=MAXLEN, padding="pre", truncating="pre")

# Input fields
review_text = st.text_area(
    "Movie Review Likhein",
    value="This movie was amazing, great acting and a gripping story.",
    height=130,
)
threshold = st.slider("Positive Threshold", min_value=0.1, max_value=0.9, value=0.5, step=0.05)

# Predict button aur output
if st.button("Predict Sentiment"):
    if not review_text.strip():
        st.warning("Kripya pehle koi movie review likhein.")
    else:
        x_input = encode_review(review_text)
        prob = float(model.predict(x_input, verbose=0)[0][0])
        sentiment = "Positive" if prob >= threshold else "Negative"

        print(f"Review: {review_text} | Prob: {prob:.4f} | Sentiment: {sentiment}")

        if sentiment == "Positive":
            st.success(f"Sentiment: **Positive** (Probability: `{prob:.4f}`)")
        else:
            st.error(f"Sentiment: **Negative** (Probability: `{prob:.4f}`)")
