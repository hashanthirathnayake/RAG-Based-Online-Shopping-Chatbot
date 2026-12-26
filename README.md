# ShopEasy Support Chatbot

A RAG chatbot that answers customer questions from ShopEasy's policy documents,
using FAISS, Streamlit and Groq.

## Run locally

1. Install: `pip install -r requirements.txt`
2. Create `.streamlit/secrets.toml` containing `GROQ_API_KEY = "your-key"`
3. Start: `streamlit run app.py`

## Deploy on Streamlit Community Cloud

Choose this repo, set the main file to `app.py`, and add `GROQ_API_KEY` under Secrets.
