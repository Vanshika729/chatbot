# import streamlit as st
# # from google import genai
# GEMINI_API_KEY=AIzaSyBVmANTTyi5P1L4OwS2vyoJDItfFZ7F1Tc
# # API_KEY=AIzaSyBVmANTTyi5P1L4OwS2vyoJDItfFZ7F1Tc
# # # client=genai.Client(api_key=API-KEY)
# # client=genai.Client(api_key=st.secrets["GEMINI_API-KEY"])
# st.header("My First App")
# t=st.text_input("Input:")
# # st.chat_input("Your Message:")
# if st.button("Generate"):
#     response=client.models.generate_content(
#     model="gemini-3-flash-preview",
#     contents=["tell me about api",t]
# )
#     st.write(response.text)
#     # st.success("Button pressed")
#     # with st.spinner("Generating response"):
#     # response= st.chat_message("ai")
#     # response.write("ai says hello")
#         # st.error("Details Invalid")

# # st.header("My First App")
# # user_input=st.text_input("Input: ")
# # if st.button("Submit"):
# #     response=st.chat_message("human")
# #     response.write("AI says hiii")
import streamlit as st
from mistralai import Mistral

# ------------------------------
# Page Title
# ------------------------------
st.title("📌 Free Mistral API Chatbot")

# ------------------------------
# Load API Key from secrets
# ------------------------------
MISTRAL_API_KEY = st.secrets["MISTRAL"]["api_key"]

if not MISTRAL_API_KEY:
    st.error("❗ Add your Mistral API key in .streamlit/secrets.toml")
    st.stop()

# ------------------------------
# Initialize Mistral Client
# ------------------------------
client = Mistral(api_key=MISTRAL_API_KEY)

# ------------------------------
# Chat History
# ------------------------------
if "history" not in st.session_state:
    st.session_state["history"] = []

# ------------------------------
# User Input
# ------------------------------
user_input = st.text_input("Enter your message:")

# ------------------------------
# Function to get response
# ------------------------------
def get_mistral_response(user_message):
    messages = [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": user_message}
    ]

    response = client.chat.complete(
        model="mistral-small-latest",
        messages=messages
    )

    return response.choices[0].message.content

# ------------------------------
# When user submits
# ------------------------------
if user_input:
    st.session_state.history.append({"role": "user", "content": user_input})

    with st.spinner("🤖 Thinking..."):
        reply_text = get_mistral_response(user_input)

    st.session_state.history.append({"role": "assistant", "content": reply_text})

# ------------------------------
# Display History
# ------------------------------
for chat in st.session_state.history:
    if chat["role"] == "user":
        st.markdown(f"**You:** {chat['content']}")
    else:
        st.markdown(f"**AI:** {chat['content']}")
