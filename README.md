# ShopEasy Support Chatbot

A RAG chatbot that answers customer questions from ShopEasy's policy documents,
using FAISS, Streamlit and Groq.

## Run locally

1. Install: `pip install -r requirements.txt`
2. Create `.streamlit/secrets.toml` containing `GROQ_API_KEY = "your-key"`
3. Start: `streamlit run app.py`

## Deploy on Streamlit Community Cloud

Choose this repo, set the main file to `app.py`, and add `GROQ_API_KEY` under Secrets.

- Normal questions (policy-based questions)
<img width="1265" height="1021" alt="image" src="https://github.com/user-attachments/assets/0a4ee797-592a-426e-996f-d22095cbcc14" />

- Real customer wording (conversational questions)
<img width="1231" height="1021" alt="image" src="https://github.com/user-attachments/assets/f79c8fcd-0dbe-416e-8d71-64ea202e7ad1" />

- Questions about content NOT available in the policy documents
<img width="1258" height="1023" alt="image" src="https://github.com/user-attachments/assets/e14c86b4-a071-4aae-969b-9f9c271fa52a" />

