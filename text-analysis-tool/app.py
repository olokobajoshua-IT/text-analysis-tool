import streamlit as st
from nltk.tokenize import word_tokenize, sent_tokenize

st.title("Text Analysis Tool")

text = st.text_area("Enter your text:")

if text:
    characters = len(text)
    words = [word for word in word_tokenize(text) if word.isalpha()]
    sentences = sent_tokenize(text)

    st.subheader("Results")
    st.write("Characters:", characters)
    st.write("Words:", len(words))
    st.write("Sentences:", len(sentences))