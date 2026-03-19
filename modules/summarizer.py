import re
from typing import List
from collections import Counter
import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import nltk

# -----------------------------
# NLTK SETUP
# -----------------------------
nltk.download("punkt", quiet=True)
from nltk.tokenize import sent_tokenize

# -----------------------------
# MODEL CONFIG
# -----------------------------
MODEL_NAME = "google/flan-t5-base"

device = "cuda" if torch.cuda.is_available() else "cpu"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME).to(device)

model.eval()

print(f"Model loaded on {device}")

# -----------------------------
# PROMPTS
# -----------------------------
LEVEL_PROMPTS = {

    "school": (
        "You are a helpful teacher explaining research to school students.\n\n"

        "Task: Summarize the following academic text for students aged 12–14.\n"
        "Write one paragraph of 5–6 short sentences.\n\n"

        "Guidelines:\n"
        "- Use very simple everyday words.\n"
        "- Replace technical terms with easy explanations.\n"
        "- Explain ideas in a way a middle-school student can understand.\n"
        "- Focus only on the main purpose and benefits of the system.\n\n"

        "Rules:\n"
        "- Do not copy complex sentences from the text.\n"
        "- Do not use technical terms like architecture, algorithm, pipeline, API, or visualization.\n"
        "- If a technical term appears, explain it in simple words.\n"
        "- Write clear and short sentences.\n"
        "- Write one paragraph only.\n\n"

        "Text:\n"
    ),

    "ug": (
        "You are an assistant that writes clear academic summaries.\n\n"

        "Task: Summarize the following academic text for undergraduate students "
        "in one paragraph of about 8–10 sentences.\n\n"

        "Explain clearly:\n"
        "- the research objective\n"
        "- the method or system proposed\n"
        "- how it works\n"
        "- the main findings or benefits\n\n"

        "Rules:\n"
        "- Only use information present in the text.\n"
        "- Do not invent results.\n"
        "- Preserve important relationships or comparisons.\n"
        "- Avoid repeating the same phrase at the start of sentences.\n"
        "- Write one coherent paragraph.\n\n"

        "Text:\n"
    ),

    "expert": (
        "You are an expert research assistant that writes technical summaries.\n\n"

        "Task: Summarize the following academic text for expert readers "
        "in one paragraph of 10–12 sentences.\n\n"

        "The summary must clearly describe:\n"
        "- the research problem\n"
        "- dataset or input features used\n"
        "- algorithms or models applied\n"
        "- system architecture or pipeline\n"
        "- key results or contributions\n\n"

        "Guidelines:\n"
        "- Use precise academic language.\n"
        "- Mention specific algorithms, models, or methods when available.\n"
        "- Mention system components or modules if described.\n"
        "- Preserve technical meaning.\n"
        "- Avoid generic phrases like 'this study shows'.\n"
        "- Write one coherent technical paragraph.\n\n"

        "Text:\n"
    ),
}

# -----------------------------
# GENERATION SETTINGS
# -----------------------------
GENERATION_CONFIG = {
    "school": dict(max_new_tokens=120),
    "ug": dict(max_new_tokens=180),
    "expert": dict(max_new_tokens=260),
}

# -----------------------------
# KEY SENTENCE EXTRACTION
# -----------------------------
def extract_key_sentences(text, max_sentences=10):

    sentences = sent_tokenize(text)

    if len(sentences) <= max_sentences:
        return text

    words = re.findall(r'\w+', text.lower())

    freq = Counter(words)

    sentence_scores = {}

    for sent in sentences:

        score = 0

        for word in re.findall(r'\w+', sent.lower()):
            score += freq[word]

        sentence_scores[sent] = score

    ranked = sorted(
        sentence_scores,
        key=sentence_scores.get,
        reverse=True
    )

    selected = ranked[:max_sentences]

    ordered = [s for s in sentences if s in selected]

    return " ".join(ordered)

# -----------------------------
# TEXT CHUNKING
# -----------------------------
def chunk_text(text: str, max_chars: int = 1600) -> List[str]:

    sentences = sent_tokenize(text)

    chunks = []
    current = ""

    for sent in sentences:

        if len(current) + len(sent) <= max_chars:
            current = (current + " " + sent).strip()
        else:
            chunks.append(current.strip())
            current = sent

    if current:
        chunks.append(current.strip())

    return chunks

# -----------------------------
# CLEAN SECTION HEADERS
# -----------------------------
def preprocess_section_text(text: str, section_name=None):

    text = text.strip()

    if not text:
        return ""
    lines = text.split("\n")

    if len(lines) > 1 and len(lines[0].split()) > 4:
        text = "\n".join(lines[1:])

    if section_name:
        pattern = rf'^\s*(\d+(\.\d+)*\s*)?{re.escape(section_name)}\s*[:\-]?\s+'
        text = re.sub(pattern, '', text, flags=re.IGNORECASE)

    text = re.sub(
        r'^\s*(abstract|introduction|conclusion|results)\s*[:\-]?\s+',
        '',
        text,
        flags=re.IGNORECASE,
    )

    return text.strip()

# -----------------------------
# MODEL CALL
# -----------------------------
def _generate_single_summary(text: str, level: str):

    text = text[:2500]

    prompt = LEVEL_PROMPTS[level] + text.strip()

    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        truncation=True,
        max_length=512,
    ).to(device)

    with torch.no_grad():

        output = model.generate(
            **inputs,
            num_beams=1,
            do_sample=False,
            no_repeat_ngram_size=3,
            repetition_penalty=1.2,
            pad_token_id=tokenizer.eos_token_id,
            early_stopping=True,
            **GENERATION_CONFIG[level],
        )

    summary = tokenizer.decode(output[0], skip_special_tokens=True)

    summary = re.sub(r"\s+", " ", summary)
    summary = re.sub(r'\b(\w+)( \1\b)+', r'\1', summary)

    return summary.strip()

# -----------------------------
# FINAL SUMMARY FUNCTION
# -----------------------------
def generate_summary(text: str, level: str, section_name=None):

    text = preprocess_section_text(text, section_name)

    if not text:
        return ""

    # Extract key sentences first
    important_text = extract_key_sentences(text, max_sentences=10)

    chunks = chunk_text(important_text)

    chunk_summaries = []

    for chunk in chunks:

        s = _generate_single_summary(chunk, level)

        if s:
            chunk_summaries.append(s)

    if not chunk_summaries:
        return ""

    combined = " ".join(chunk_summaries)

    if len(chunk_summaries) > 1:

        combined_prompt = (
            "Combine the following partial summaries into ONE coherent paragraph. "
            "Remove repetition and keep only the most important information. "
            "Do not add new information.\n\n"
            + combined
        )

        final_summary = _generate_single_summary(combined_prompt, level)

    else:
        final_summary = chunk_summaries[0]

    final_summary = re.sub(r"\s+", " ", final_summary)

    return final_summary.strip()