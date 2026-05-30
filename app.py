import streamlit as st
from deep_translator import GoogleTranslator
import pyperclip

st.set_page_config(page_title="Language Translation Tool")

st.title("🌍 AI Language Translation Tool")
st.write("Translate text between different languages")

languages = {
    "English": "en",
    "Tamil": "ta",
    "Hindi": "hi",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja",
    "Chinese": "zh-CN",
    "Arabic": "ar"
}

source = st.selectbox(
    "Select Source Language",
    list(languages.keys())
)

target = st.selectbox(
    "Select Target Language",
    list(languages.keys())
)

text = st.text_area(
    "Enter text",
    height=150
)

if st.button("Translate"):

    if text.strip() == "":
        st.warning("Please enter some text")
    else:

        try:
            translated = GoogleTranslator(
                source=languages[source],
                target=languages[target]
            ).translate(text)

            st.subheader("Translated Text")
            st.success(translated)

            if st.button("Copy Translation"):
                pyperclip.copy(translated)
                st.success("Copied!")

        except Exception as e:
            st.error(f"Error: {e}")