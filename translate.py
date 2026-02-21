import streamlit as st
from google import genai

# Create Gemini client securely
client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

st.header("🇺🇸 ➜ 🇪🇸 English to Spanish Translator")

# Input box
user_input = st.text_area("Enter English text:")

if st.button("Translate") and user_input:

    with st.spinner("Translating to Spanish..."):

        # Structured translation prompt
        prompt = f"""
        Translate the following English text into Spanish.
        Only return the translated text.
        
        English:
        {user_input}
        """

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )

    st.subheader("Spanish Translation:")
    st.write(response.text)