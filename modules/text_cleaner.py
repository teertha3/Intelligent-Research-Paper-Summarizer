import re

def clean_text(text):

    # Fix hyphenated line breaks
    text = re.sub(r'-\s*\n', '', text)

    # Remove journal headers
    text = re.sub(
        r'International Journal of Research Publication and Reviews.*?\n',
        '',
        text,
        flags=re.IGNORECASE
    )

    # Remove journal homepage / ISSN lines
    text = re.sub(r'Journal homepage:.*', '', text, flags=re.IGNORECASE)
    text = re.sub(r'ISSN\s*\d+-\d+', '', text, flags=re.IGNORECASE)

    # Remove standalone page numbers
    text = re.sub(r'\n\s*\d+\s*\n', '\n', text)

    # Remove large page numbers inside header lines (10972 etc)
    text = re.sub(r'\b\d{4,5}\b', '', text)

    # Remove emails
    text = re.sub(
        r'\b[\w\.-]+@[\w\.-]+\.\w+\b',
        '',
        text
    )

    # Remove URLs
    text = re.sub(
        r'https?://\S+|www\.\S+',
        '',
        text,
        flags=re.IGNORECASE
    )

    # Remove author names and affiliations between title and abstract
    text = re.sub(
        r'\n[A-Z][A-Za-z\.\s,&-]+\n(?:[A-Za-z0-9 ,&\.-]+\n){1,5}(?=\s*ABSTRACT)',
        '\n',
        text
    )

    # Remove author email lines
    text = re.sub(
        r'^[A-Z][^\n]*\n(?:.*\n){0,5}?Emails?:.*\n',
        '',
        text,
        flags=re.MULTILINE
    )


        # remove DOI labels
    text = re.sub(r'DOI\s*:?\s*\S*', '', text, flags=re.IGNORECASE)


    # remove PDF bullet characters
    text = re.sub(r'[•]', '', text)

    # remove 'o' bullets
    text = re.sub(r'\bo\s+', '', text)

    # fix merged words
    text = re.sub(r'([a-z])([A-Z])', r'\1 \2', text)

    # Normalize spaced ABSTRACT (A B S T R A C T)
    text = re.sub(
        r'A\s*B\s*S\s*T\s*R\s*A\s*C\s*T',
        'ABSTRACT',
        text,
        flags=re.IGNORECASE
    )

    
    

    # Remove figure captions
    text = re.sub(
        r'^(Fig(?:ure)?\.?\s*[-–:]?\s*\d+.*)$',
        '',
        text,
        flags=re.MULTILINE | re.IGNORECASE
    )

    # Remove table captions
    text = re.sub(
        r'^(Table\s*\d+.*)$',
        '',
        text,
        flags=re.MULTILINE | re.IGNORECASE
    )

    # Remove keywords section
    text = re.sub(
        r'Keywords?:.*',
        '',
        text,
        flags=re.IGNORECASE
    )

    # Remove acknowledgement section
    text = re.split(
        r'\bAcknowledgement\b|\bAcknowledgements\b|\bACKNOWLEDGEMENT\b',
        text
    )[0]

    # Remove references section
    text = re.split(
        r'\bReferences\b|\bREFERENCES\b|\bREFERENCES AND NOTES\b',
        text
    )[0]

    # Remove copyright / publisher lines
    text = re.sub(
        r'©.*?\n|Copyright.*?\n|All rights reserved.*?\n',
        '',
        text,
        flags=re.IGNORECASE
    )

    # Normalize spaces but keep line structure
    text = re.sub(r'[ \t]+', ' ', text)

    # Normalize excessive newlines
    text = re.sub(r'\n{3,}', '\n\n', text)

    return text.strip()