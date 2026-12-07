import streamlit as st
import pandas as pd
import numpy as np

keywords = {
    "Joy": ["love", "excellent", "great", "happy", "amazing"],
    "Anger": ["angry", "hate", "worst", "terrible", "bad"],
    "Sadness": ["sad", "upset", "unhappy", "disappointed"],
    "Surprise": ["wow", "unexpected", "surprised", "shocked"]
}

def analyse_review(review):
    review = review.lower()
    for mark in ".,!?;:":
        review = review.replace(mark, " ")
    words = review.split()
    scores = []
    for group in keywords.values():
        score = 0
        for word in words:
            if word in group:
                score += 1
        scores.append(score)
    scores = np.array(scores)
    highest = np.max(scores)
    if highest == 0:
        return "Neutral", "Neutral"
    if np.sum(scores == highest) > 1:
        return "Mixed", "Mixed"
    emotion = list(keywords.keys())[np.argmax(scores)]
    if emotion == "Joy":
        sentiment = "Positive"
    elif emotion in ["Anger", "Sadness"]:
        sentiment = "Negative"
    else:
        sentiment = "Mixed"
    return emotion, sentiment

st.title("Emotion Analysis for Product Reviews")
st.write("Enter a review to find its likely emotion.")
review = st.text_area("Product review")
if st.button("Analyse Review"):
    if review.strip():
        emotion, sentiment = analyse_review(review)
        st.success("Detected emotion: " + emotion)
        st.write("Sentiment: " + sentiment)
    else:
        st.warning("Please enter a review.")

st.subheader("Sample review analysis")
samples = [
    "I love this product. Excellent quality!",
    "This is the worst product. I hate it.",
    "I am disappointed and sad.",
    "Wow! The result was unexpected.",
    "The package arrived on Monday.",
    "Great design but terrible quality."
]
if st.button("Analyse Sample Reviews"):
    rows = []
    for item in samples:
        emotion, sentiment = analyse_review(item)
        rows.append([item, emotion, sentiment])
    df = pd.DataFrame(rows, columns=[
        "Review", "Emotion", "Sentiment"])
    st.dataframe(df, hide_index=True)
    st.bar_chart(df["Emotion"].value_counts())
    positive = np.sum(df["Sentiment"] == "Positive")
    negative = np.sum(df["Sentiment"] == "Negative")
    st.write("Positive reviews:", int(positive))
    st.write("Negative reviews:", int(negative))
