import streamlit as st
from google import genai

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

st.title("AI Story Generator")

idea = st.text_input("Enter story idea:")
author = st.text_input("Enter author style:")

if st.button("Generate Story"):
    if idea and author:
        with st.spinner("Generating..."):
            response = client.models.generate_content(
                model="gemini-2.0-flash",   # ← TRY THIS
                contents=f"""
                Write a short creative story based on:
                {idea}

                The story should be written in the style of {author}.
                """
            )
        st.write(response.text)
    else:
        st.warning("Please fill both fields.")