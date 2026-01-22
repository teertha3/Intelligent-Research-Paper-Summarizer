from transformers import pipeline

summarizer = pipeline(
    "summarization",
    model="facebook/bart-large-cnn"
)

def get_prompt(original_level, target_level):
    if original_level == "school":
        if target_level == "school":
            return "Summarize concisely without simplifying the language:\n\n"
        if target_level == "ug":
            return "Summarize clearly with slightly more academic tone:\n\n"
        return "Summarize with added technical context and formal terminology:\n\n"

    if original_level == "ug":
        if target_level == "school":
            return (
                "Summarize in very simple language. "
                "Explain concepts clearly for school students:\n\n"
            )
        if target_level == "ug":
            return "Summarize concisely for undergraduate students:\n\n"
        return (
            "Summarize with technical depth and domain-specific terminology:\n\n"
        )

    # original_level == "expert"
    if target_level == "school":
        return (
            "Summarize using simple words and short sentences. "
            "Explain concepts intuitively for beginners:\n\n"
        )
    if target_level == "ug":
        return (
            "Summarize with moderate technical detail, "
            "removing heavy jargon:\n\n"
        )
    return (
        "Provide a detailed technical summary focusing on methodology and results:\n\n"
    )

def get_length_params(original_level, target_level):
    if original_level == target_level:
        return 150, 80

    if original_level == "expert" and target_level == "school":
        return 140, 60

    if original_level == "school" and target_level == "expert":
        return 200, 100

    return 170, 90
def generate_summary(text, original_level, target_level):
    prompt = get_prompt(original_level, target_level)
    max_len, min_len = get_length_params(original_level, target_level)

    input_text = prompt + text[:3000]  # token safety

    summary = summarizer(
        input_text,
        max_length=max_len,
        min_length=min_len,
        do_sample=False
    )[0]["summary_text"]

    return summary

def summarize_section(section_text, section_level):
    return {
        "school": generate_summary(section_text, section_level, "school"),
        "ug": generate_summary(section_text, section_level, "ug"),
        "expert": generate_summary(section_text, section_level, "expert")
    }
