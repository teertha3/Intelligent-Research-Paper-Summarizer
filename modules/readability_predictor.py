import joblib
import os
import numpy as np

from modules.feature_utils import extract_features

# Path to trained model
MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "..",
    "models",
    "best_readability_model.pkl"
)

# Load model once
readability_model = joblib.load(MODEL_PATH)

# Feature order MUST match training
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

    pred = readability_model.predict(feature_vector)[0]

    # FIX: map numeric label to string
    label_map = {
    0: "expert",   # Advanced
    1: "school",   # Elementary
    2: "ug"        # Intermediate
    }
    return label_map[int(pred)]

