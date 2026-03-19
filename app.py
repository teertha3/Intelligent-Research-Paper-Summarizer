import streamlit as st

from modules.pdf_extractor import extract_text_from_pdf
from modules.text_cleaner import clean_text
from modules.segmenter import segment_text
from modules.readability_predictor import  predict_section_readability
from modules.summarizer import generate_summary
from modules.summary_aggregator import aggregate_section_summaries

import os
os.environ["STREAMLIT_WATCHER_TYPE"]="none"

def clean_section_text(text):
    headers = {
        "abstract",
        "introduction",
        "methodology",
        "methods",
        "results",
        "results and discussion",
        "discussion",
        "conclusion",
        "conclusions"
    }

    lines = text.split("\n")
    cleaned_lines = [
        line for line in lines
        if line.strip().lower() not in headers
    ]

    return " ".join(cleaned_lines)



st.set_page_config(
    page_title="Intelligent Research Paper Summarizer",
    layout="wide"
)

st.title("📄 Intelligent Research Paper Summarizer")

uploaded_file = st.file_uploader(
    "Upload Research Paper (PDF)",
    type=["pdf"]
)

if uploaded_file is not None:
    st.success("PDF uploaded successfully!")
    st.write("File name:", uploaded_file.name)

    with st.spinner("Extracting and processing paper..."):

        # 1. PDF → text
        raw_text = extract_text_from_pdf(uploaded_file)

        # 2. Clean text
        cleaned_text = clean_text(raw_text)

        # 3. Segment text
        sections = segment_text(cleaned_text)

        # Detect fallback
        is_fallback = all(sec["section"] == "chunk" for sec in sections)

        # 4. Predict readability
        for sec in sections:
            sec["readability"] = predict_section_readability(sec["text"],section_name=sec["section"])

        st.subheader("📊 Input Text Complexity Analysis")

        complexity_map = {
            "school": "Low Complexity (Simple Language)",
            "ug": "Medium Complexity (Academic Language)",
            "expert": "High Complexity (Technical Language)"
        }

        for i, sec in enumerate(sections, 1):
            if sec["section"] in {"unknown", "title"}:
                section_name = "Title"
            else:
                section_name = sec["section"].replace("_", " ").title()
            complexity_label = complexity_map.get(sec["readability"], sec["readability"])
            st.markdown(
                f"**Section {i}: `{section_name}`**  \n"
                f"Input Complexity: **{complexity_label}**"
        )
        st.info(
            "Input complexity reflects the linguistic difficulty of the source text. "
            "Audience-specific summaries are generated independently."
        )


        # 5. Summarization (FIXED)
        section_summaries = {
            "school": [],
            "ug": [],
            "expert": []
        }

        if is_fallback:
            merged_text = " ".join(sec["text"] for sec in sections)
            merged_text = clean_section_text(merged_text)

            section_summaries["school"].append(
                generate_summary(merged_text, "school", "Full Paper")
            )
            section_summaries["ug"].append(
                generate_summary(merged_text, "ug", "Full Paper")
            )
            section_summaries["expert"].append(
                generate_summary(merged_text, "expert", "Full Paper")
            )

        else:
            for sec in sections:
                if sec["section"] == "abstract":
                    continue   # DO NOT summarize abstract
                text = clean_section_text(sec["text"])
                section_name = sec["section"]

                section_summaries["school"].append(
                    generate_summary(text, "school", section_name)
                )
                section_summaries["ug"].append(
                    generate_summary(text, "ug", section_name)
                )
                section_summaries["expert"].append(
                    generate_summary(text, "expert", section_name)
                )

        # 6. Aggregate summaries (CORRECT)
        final_summaries = aggregate_section_summaries(section_summaries)




    st.success("Summaries generated successfully!")

    # DISPLAY OUTPUTS
    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("🧒 School Level Summary")
        st.text_area("School Summary", final_summaries["school"], height=420)
        st.download_button(
            "⬇️ Download School Summary",
            final_summaries["school"],
            file_name="school_summary.txt"
        )

    with col2:
        st.subheader("🎓 Undergraduate Level Summary")
        st.text_area("UG Summary", final_summaries["ug"], height=420)
        st.download_button(
            "⬇️ Download UG Summary",
            final_summaries["ug"],
            file_name="ug_summary.txt"
        )

    with col3:
        st.subheader("🧠 Expert Level Summary")
        st.text_area("Expert Summary", final_summaries["expert"], height=420)
        st.download_button(
            "⬇️ Download Expert Summary",
            final_summaries["expert"],
            file_name="expert_summary.txt"
        )