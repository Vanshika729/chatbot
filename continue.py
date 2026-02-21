import streamlit as st
from google import genai

# Initialize Gemini client
client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

st.title("Continuous Chatbot")

# Create memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show old messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input box (auto reappears)
prompt = st.chat_input("Ask something...")

if prompt:
    # Show user message
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Send FULL conversation for memory
    with st.spinner("Thinking..."):
        response = client.models.generate_content(
            model="gemini-2.0-flash",   # ✅ Working model
            contents=[m["content"] for m in st.session_state.messages]
        )

    reply = response.text

    # Show assistant reply
    st.chat_message("assistant").markdown(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})