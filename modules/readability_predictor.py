import joblib
import os
import numpy as np
from collections import Counter

from modules.feature_utils import extract_features

# Path to trained model 
MODEL_PATH = os.path.join( os.path.dirname(__file__), "..", "models", "best_readability_model.pkl" ) 
# Loading model
readability_model = joblib.load(MODEL_PATH)
SCALER_PATH = os.path.join(
    os.path.dirname(__file__),
    "..",
    "models",
    "scaler.pkl"
)

scaler = joblib.load(SCALER_PATH)

#defining feature order
FEATURE_ORDER = [
    "avg_sentence_length",
    "avg_word_length",
    "flesch_reading_ease",
    "gunning_fog",
    "num_words",
    "num_sentences",
    "type_token_ratio",
    "percent_complex_words",
    "avg_syllables_per_word",
    "noun_ratio",
    "verb_ratio",
    "avg_zipf_frequency",
    "sentence_variance"
]


def predict_readability(text):
    features = extract_features(text)

    feature_vector = np.array([
        features[f] for f in FEATURE_ORDER
    ]).reshape(1, -1)

    # Applying same scaler used in training
    feature_vector = scaler.transform(feature_vector)

    pred = readability_model.predict(feature_vector)[0]

    flesch = features["flesch_reading_ease"]
    fog = features["gunning_fog"]
    avg_len = features["avg_sentence_length"]

    # Strong SCHOOL gate
    if flesch > 60 and fog < 8 and avg_len < 15:
        return "school"

    # UG vs Expert calibration

    if pred == 2 and fog < 17 and avg_len < 30:
        return "ug"

    label_map = {
        0: "school",
        1: "ug",
        2: "expert"
    }

    return label_map[int(pred)]




def split_into_paragraphs(text, min_words=15):
    #Split section text into paragraph-sized units while preserving short but information-dense academic content.
    paras = [p.strip() for p in text.split("\n") if p.strip()]
    merged = []
    buffer = []

    for p in paras:
        buffer.append(p)
        if len(" ".join(buffer).split()) >= min_words:
            merged.append(" ".join(buffer))
            buffer = []

    if buffer:
        merged.append(" ".join(buffer))

    return merged

def predict_section_readability(section_text, section_name=None):
    paragraphs = split_into_paragraphs(section_text)

    if not paragraphs:
        return predict_readability(section_text)

    preds = [predict_readability(p) for p in paragraphs]

    # Count predictions
    counts = Counter(preds)

    total = len(preds)

    school_ratio = counts.get("school", 0) / total
    ug_ratio = counts.get("ug", 0) / total
    expert_ratio = counts.get("expert", 0) / total

    #Decision logic (calibrated)
    if school_ratio >= 0.5:
        return "school"

    if expert_ratio >= 0.5:
        return "expert"

    # Otherwise UG dominates or mixed
    return "ug"








