# Sentiment Analysis Web App (BiLSTM + Doc2Vec)

## 📌 Overview
This project is a sentiment analysis web application that predicts whether a given text is **Positive, Neutral, or Negative** using deep learning and NLP techniques.

The system combines:
- **Doc2Vec** for text vectorization
- **BiLSTM (Bidirectional LSTM)** for sequence modeling
- **Flask** for backend API
- **Streamlit** for frontend UI

---

## 🗂️ Project Structure

sentiment-analysis-app/
│── backend/
│   ├── app.py              # Flask API
│   ├── train.ipynb         # Model training
│   ├── predict.ipynb       # Testing / inference
│   ├── models/             # Saved models (ignored)
│   ├── requirements.txt
│
│── frontend/
│   ├── streamlit_app.py    # Streamlit UI
│   ├── requirements.txt
│
│── data/                   # Dataset (ignored)
│── .gitignore
│── README.md

---

## ⚙️ Tech Stack

- Python
- TensorFlow / Keras (BiLSTM)
- Gensim (Doc2Vec)
- Flask (API)
- Streamlit (Frontend)
- NumPy, Pandas, spaCy

---

## 🛠️ Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/Rewulo/sentiment-analysis-app.git
cd sentiment-analysis-app