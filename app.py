
import streamlit as st
from google import genai

st.set_page_config(page_title="ECE SMART AI", page_icon="🤖")

st.title("🤖 ECE SMART AI")
st.subheader("ECE Department Intelligent Learning Assistant")

st.write("Welcome, Students and Faculty!")

try:
    api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    api_key = None

if api_key:
    client = genai.Client(api_key=api_key)

    if "chat" not in st.session_state:
        st.session_state.chat = client.chats.create(
            model="gemini-3.5-flash-lite"
        )

    question = st.chat_input("Ask your question...")

    if question:
        st.write("You:", question)
        try:
            response = st.session_state.chat.send_message(question)
            st.write("AI Assistant:", response.text)
        except Exception as e:
            st.error(str(e))
else:
    st.info("AI assistant setup is in progress.")
