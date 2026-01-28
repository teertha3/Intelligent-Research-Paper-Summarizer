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
                "Summarize the following academic text for school-level readers.\n"
                "- Use simple and clear language\n"
                "- Shorten sentences and remove complex structure\n"
                "- Keep the main idea and outcome only\n"
                "- Avoid academic phrases and formal research wording\n"
                "- Paraphrase instead of copying sentences\n\n"
            )
        return (
            "Rewrite the following academic text for school students.\n"
            "- Use very simple words and short sentences\n"
            "- Explain ideas step-by-step\n"
            "- Remove technical and academic language\n"
            "- Do NOT copy phrases from the original text\n"
            "- Focus on what happens and why it matters\n\n"
        )

    if target_level == "ug":
        if original_level == "ug":
            return (
                "Summarize the following academic text for undergraduate students.\n"
                "- Use clear and structured academic language\n"
                "- Clearly state the purpose and key findings\n"
                "- Remove redundant background information\n"
                "- Paraphrase ideas instead of reusing sentences\n"
                "- Maintain technical accuracy without over-detailing\n\n"
            )
        return (
            "Summarize the following academic text for undergraduate students.\n"
            "- Explain the study purpose, method, and findings\n"
            "- Mention both benefits and limitations if present\n"
            "- Use readable academic language\n"
            "- Avoid sentence-level repetition\n"
            "- Avoid expert-level depth\n\n"
        )

    if original_level == "expert":
        return (
            "Provide a concise expert-level summary of the following academic text.\n"
            "- Preserve domain-specific terminology\n"
            "- Remove introductory and general background content\n"
            "- Focus on core arguments, methods, and conclusions\n"
            "- Avoid explanatory or educational tone\n\n"
        )

    return (
        "Provide an expert-level technical summary of the following academic text.\n"
        "- Assume strong prior domain knowledge\n"
        "- Focus on analytical insights, evaluation, or implications\n"
        "- Remove basic explanations and contextual background\n"
        "- Use formal, precise academic language\n"
        "- Paraphrase rather than reuse original phrasing\n\n"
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
