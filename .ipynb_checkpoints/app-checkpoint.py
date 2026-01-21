import streamlit as st
from modules.pdf_extractor import extract_text_from_pdf
from modules.text_cleaner import clean_text

st.title("Intelligent Research Paper Summarizer")

uploaded_file = st.file_uploader("Upload Research Paper (PDF)", type="pdf")

if uploaded_file:
    st.success("PDF uploaded successfully!")
    st.write("File name:", uploaded_file.name)

from modules.pdf_extractor import extract_text_from_pdf

if uploaded_file:
    raw_text = extract_text_from_pdf(uploaded_file)
    st.write(raw_text[:1000])  # preview only

from modules.text_cleaner import clean_text

cleaned_text = clean_text(raw_text)
st.write(cleaned_text[:1000])
with open("data/clean_text.txt", "w", encoding="utf-8") as f:
    f.write(cleaned_text)

