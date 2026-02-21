import streamlit as st
# import time
from google import genai
API_KEY= "AIzaSyBVmANTTyi5P1L4OwS2vyoJDItfFZ7F1Tc"
client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
# client = genai.Client(api_key=API_KEY)


st.header("My first app")
t= st.text_input("Input: ")
# st.chat_input("Your Message: ")
if st.button("Generate") and t:
   
    response=client.models.generate_content(
    model="gemini-3-flash-preview",
    contents=t)
    st.write(response.text)
    # model="gemini-1.5-flash",
    # st.subheader("English to Spanish Translator")

    # translate_text = st.text_input("Enter English text to translate:", key="translate_input")

    # if st.button("Translate", key="translate_button"):
    #     if translate_text:
    #         with st.spinner("Translating..."):
    #             translation_response = client.models.generate_content(
    #                 model="gemini-1.5-flash",
    #                 contents=f"Translate this to Spanish:\n\n{translate_text}"
    #             )

    #         st.success("Translation Complete")
    #         st.write("Spanish Translation:")
    #         st.write(translation_response.text)
    #     else:
    #         st.warning("Please enter text to translate.")






#     with st.spinner("Generating Response"):
#         time.sleep(3)
#         st.success("Button Pressed")
#         st.error("Button Pressed")
#         st.warning("Button Pressed")
#     response = st.chat_message("assistant")
#     response.write("AI says hello")
# with st.sidebar:
#     st.title("Settings")
#     temperature = st.slider("Creativity Level", 0.0, 1.0, 0.5)
#     theme = st.selectbox("Theme", ["Friendly", "Professional", "Funny"])    


# Secure way

