import streamlit as st

import config
from llm import generate_answer
from rag import search

st.set_page_config(page_title="ShopEasy Support", page_icon="🛍️")
st.title("🛍️ ShopEasy Support")
st.caption("Ask about delivery, returns, payments, orders and warranty.")


def show(message):
    with st.chat_message(message["role"]):
        st.markdown(message["content"].replace("$", "\\$"))
        if message["role"] == "assistant":
            st.caption(f"Source: {message['source']}")


if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    show(message)

question = st.chat_input("Type your question", max_chars=500)

if question:
    user_message = {"role": "user", "content": question}
    st.session_state.messages.append(user_message)
    show(user_message)

    answer, source = config.NOT_FOUND, "none"
    try:
        with st.spinner("Searching..."):
            chunks = search(question)
            if chunks:
                reply = generate_answer(question, chunks)
                # Ignore curly apostrophes when checking for the "not found" reply
                if reply and config.NOT_FOUND not in reply.replace("\u2019", "'"):
                    answer = reply
                    source = ", ".join(sorted({c["source"] for c in chunks}))
    except Exception as error:
        print("Error:", error)  # visible in the Streamlit logs only
        answer = "Sorry, something went wrong. Please try again shortly."

    bot_message = {"role": "assistant", "content": answer, "source": source}
    st.session_state.messages.append(bot_message)
    show(bot_message)
