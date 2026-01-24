import streamlit as st
from transformers import pipeline

@st.cache_resource
def load_summarizer():
    return pipeline(
    "text2text-generation",
    model="google/flan-t5-base"
    )


def get_summarizer():
    return load_summarizer()


def get_prompt(original_level, target_level):

    if target_level == "school":
        if original_level == "school":
            return (
                "Summarize the following text concisely for school students.\n"
                "- Keep language simple\n"
                "- Do NOT oversimplify further\n"
                "- Preserve original meaning\n\n"
            )
        return (
            "Rewrite the following text for school students.\n"
            "- Use very simple words\n"
            "- Use short sentences\n"
            "- Explain ideas clearly for beginners\n\n"
        )

    if target_level == "ug":
        if original_level == "ug":
            return (
                "Summarize the following text concisely for undergraduate students.\n"
                "- Use clear academic language\n"
                "- Explain the purpose of the study\n"
                "- Avoid repeating the same sentence\n"
                "- Preserve technical accuracy\n\n"
            )
        return (
            "Summarize the following text for undergraduate students.\n"
            "- Use clear academic language\n"
            "- Mention key benefits and limitaions\n"
            "- Include purpose and key findings\n"
            "- Avoid repeating the same sentences\n"
            "- Avoid unnecessary complexity\n\n"
        )

    # target_level == "expert"
    if original_level == "expert":
        return (
            "Provide a concise technical summary.\n"
            "- Preserve terminology\n"
            "- Focus on key points\n\n"
        )
    return (
        "Provide a technical summary of the following text.\n"
        "- Focus on analytical perspective\n"
        "- Use formal academic language\n"
        "- Avoid repeating background statements\n"
        "- Emphasize implications or evaluation\n"
        "- Assume prior domain knowledge\n\n"
    )



def get_length_params(target_level):
    if target_level=="school":
        return 120, 60

    if target_level == "ug":
        return 170, 90

    return 220,120

def generate_summary(text, original_level, target_level):
    summarizer = get_summarizer()   # ✅ LOADS CACHED MODEL HERE

    prompt = get_prompt(original_level, target_level)
    max_len, min_len = get_length_params(target_level)

    input_text = prompt + text[:2000]  # token safety

    summary = summarizer(
        input_text,
        max_length=max_len,
        min_length=min_len,
        do_sample=False,
        no_repeat_ngram_size=3,
        repetition_penalty=1.2
    )[0]["generated_text"]



    return summary.strip()


def summarize_section(section_text, section_level):
    return {
        "school": generate_summary(section_text, section_level, "school"),
        "ug": generate_summary(section_text, section_level, "ug"),
        "expert": generate_summary(section_text, section_level, "expert")
    }
