import streamlit as st

st.title("Intelligent Research Paper Summarizer")

uploaded_file = st.file_uploader("Upload Research Paper (PDF)", type="pdf")

if uploaded_file:
    st.success("PDF uploaded successfully!")
    st.write("File name:", uploaded_file.name)
