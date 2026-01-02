import re

def clean_text(text):
    # Remove multiple spaces
    text = re.sub(r'\s+', ' ', text)

    # Remove references section
    text = re.split(r'References|REFERENCES', text)[0]

    # Remove page numbers
    text = re.sub(r'\n\d+\n', '\n', text)

    return text.strip()
