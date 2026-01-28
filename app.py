import streamlit as st

from modules.pdf_extractor import extract_text_from_pdf
from modules.text_cleaner import clean_text
from modules.segmenter import segment_text
from modules.readability_predictor import predict_readability
from modules.summarizer import generate_summary
from modules.summary_aggregator import aggregate_section_summaries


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
            sec["readability"] = predict_readability(sec["text"])
        st.subheader("📊 Readability Prediction per Section")

        for i, sec in enumerate(sections, 1):
            st.markdown(
                f"**Section {i}: `{sec['section']}` → "
                f"Readability Level: `{sec['readability']}`**"
        )


        # 5. Summarization
        section_summaries = {
            "school": [],
            "ug": [],
            "expert": []
        }

        if is_fallback:
            merged_text = " ".join(sec["text"] for sec in sections)

            section_summaries["school"].append(
                generate_summary(merged_text, "school", "school")
            )
            section_summaries["ug"].append(
                generate_summary(merged_text, "ug", "ug")
            )
            section_summaries["expert"].append(
                generate_summary(merged_text, "expert", "expert")
            )

        else:
            for sec in sections:
                text = sec["text"]

                section_summaries["school"].append(
                    generate_summary(text, "school", "school")
                )
                section_summaries["ug"].append(
                    generate_summary(text, "ug", "ug")
                )
                section_summaries["expert"].append(
                    generate_summary(text, "expert", "expert")
                )

        # 6. Aggregate summaries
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
