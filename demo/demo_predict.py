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
    "Online learning tools have become common in school education. This study examines how digital platforms such as video lectures and learning apps affect students’ study habits. A surveybased case study was conducted among secondary school students. The findings show that online tools can improve understanding and engagement when used properly, but excessive screen time may reduce focus. Balanced usage plays an important role in effective learning.",
    "Previous research highlights both positive and negative effects of social media on education. Some studies suggest that social networking platforms enhance collaborative learning and peer interaction. Other studies emphasize issues such as procrastination, multitasking, and cognitive overload. The mixed findings indicate that the impact of social media depends on usage patterns and purpose.",
    "Cognitive Load Theory suggests that excessive linguistic complexity can hinder comprehension. Readability metrics such as sentence length, lexical density, and syntactic depth provide measurable indicators of textual complexity. These features collectively influence reader engagement and understanding."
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
