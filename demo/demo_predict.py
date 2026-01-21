import joblib
import pandas as pd
import os
import sys

# Add modules folder to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../modules")))

from feature_utils import extract_features

# Load trained model (ROBUST PATH)
model_path = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../models/best_readability_model.pkl")
)
model = joblib.load(model_path)

# Demo paragraphs
demo_texts = [
    "The cat sat on the mat. It was a sunny day.",
    "Plants make their own food using sunlight, water, and carbon dioxide. This process helps them grow and produce oxygen.",
    "Quantum entanglement represents a non-classical correlation between quantum systems."
]

# Extract features
demo_features = [extract_features(text) for text in demo_texts]
demo_df = pd.DataFrame(demo_features)

# Ensure correct feature order
feature_order = [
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
demo_df = demo_df[feature_order]

# Predict
predictions = model.predict(demo_df)

label_map = {0: "Easy", 1: "Medium", 2: "Hard"}

for text, pred in zip(demo_texts, predictions):
    print("\nTEXT:", text)
    print("PREDICTED LEVEL:", label_map[pred])
    print("-" * 50)
