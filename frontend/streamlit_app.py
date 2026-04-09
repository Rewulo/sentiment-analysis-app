import streamlit as st
import requests

# Page configuration
st.set_page_config(page_title="Sentiment Analysis", layout="centered")

# Title and description
st.title("Sentiment Analysis App")
st.write("Enter a product review below and get the sentiment prediction.")

# User input
user_text = st.text_input("Review:", "")

if st.button("Submit") and user_text:
    # Send POST request to Flask backend
    response = requests.post(
        "http://127.0.0.1:5001/predict",  # Flask backend URL (make sure it's running on port 5001)
        json={"text": user_text}
    )
    
    if response.status_code == 200:
        sentiment = response.json().get("sentiment")
        st.success(f"Sentiment: {sentiment}")
    else:
        st.error("Error with the prediction request. Please try again.")
else:
    st.warning("Please enter a review text.")
