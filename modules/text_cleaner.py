import re

def clean_text(text):
    # Fix hyphenated line breaks
    text = re.sub(r'-\s*\n', '', text)

    # Remove standalone page numbers
    text = re.sub(r'\n\s*\d+\s*\n', '\n', text)

    # Remove references section
    text = re.split(
        r'\bReferences\b|\bREFERENCES\b|\bREFERENCES AND NOTES\b',
        text
    )[0]

    # Remove emails
    text = re.sub(
        r'\b[\w\.-]+@[\w\.-]+\.\w+\b',
        '',
        text
    )

    # Remove URLs and DOIs
    text = re.sub(
        r'https?://\S+|www\.\S+|doi:\S+',
        '',
        text,
        flags=re.IGNORECASE
    )

    # Remove copyright / publisher lines
    text = re.sub(
        r'©.*?\n|Copyright.*?\n|All rights reserved.*?\n',
        '',
        text,
        flags=re.IGNORECASE
    )

    # Remove figure and table captions
    text = re.sub(
        r'^(Figure|Fig\.|Table)\s+\d+.*$',
        '',
        text,
        flags=re.MULTILINE
    )

    # Normalize spaces but KEEP newlines
    text = re.sub(r'[ \t]+', ' ', text)

    # Normalize excessive newlines (keep structure)
    text = re.sub(r'\n{3,}', '\n\n', text)


    return text.strip()
