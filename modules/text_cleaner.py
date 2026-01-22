import re

def clean_text(text):
    # Fix hyphenated line breaks
    text = re.sub(r'-\n', '', text)

    # Remove multiple newlines
    text = re.sub(r'\n+', '\n', text)

    # Remove multiple spaces
    text = re.sub(r'\s+', ' ', text)

    # Remove references section
    text = re.split(r'\bReferences\b|\bREFERENCES\b', text)[0]

    # Remove figure and table captions
    text = re.sub(r'(Figure|Fig\.|Table)\s+\d+.*', '', text)

    # Remove standalone page numbers
    text = re.sub(r'\n\d+\n', '\n', text)

    return text.strip()
