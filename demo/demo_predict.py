import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# Importing predictor
from modules.readability_predictor import predict_readability

test_texts = {
    "school": "Plants need sunlight and water to grow. Leaves help plants make food.",
    "ug": "Technology plays an important role in today’s society by shaping the way people work and communicate. While new innovations increase efficiency and convenience, they also raise concerns about privacy and ethical use.",
    "expert": "We propose a transformer-based architecture leveraging self-attention mechanisms for contextual embedding optimization."
}

print("\n===== USING predict_readability function=====\n")

for true_label, text in test_texts.items():
    pred = predict_readability(text)
    print(f"Actual Level: {true_label}")
    print(f"Predicted Level : {pred}")
    print("-" * 50)