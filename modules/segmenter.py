import re

# HEADER GROUP DEFINITIONS

FRONT_MATTER = [
    "abstract",
    "keywords",
    "index terms"
]

INTRODUCTION_HEADERS = [
    "introduction",
    "background",
    "problem statement",
    "motivation",
    "objectives",
    "scope of the study"
]

LITERATURE_HEADERS = [
    "literature review",
    "related work",
    "previous work",
    "state of the art",
    "survey of literature"
]

METHODOLOGY_HEADERS = [
    "methodology",
    "methods",
    "materials and methods",
    "experimental setup",
    "proposed method",
    "proposed approach",
    "system model",
    "system architecture",
    "model description",
    "algorithm",
    "implementation"
]

RESULTS_HEADERS = [
    "results",
    "experimental results",
    "evaluation",
    "performance analysis",
    "analysis and results",
    "findings",
    "observations"
]

DISCUSSION_HEADERS = [
    "discussion",
    "discussion and analysis",
    "interpretation of results"
]

CONCLUSION_HEADERS = [
    "conclusion",
    "conclusions",
    "summary",
    "concluding remarks",
    "future work",
    "limitations and future work"
]

BACK_MATTER = [
    "acknowledgment",
    "acknowledgement",
    "references",
    "bibliography",
    "appendix",
    "supplementary material"
]

ALL_HEADERS = (
    FRONT_MATTER
    + INTRODUCTION_HEADERS
    + LITERATURE_HEADERS
    + METHODOLOGY_HEADERS
    + RESULTS_HEADERS
    + DISCUSSION_HEADERS
    + CONCLUSION_HEADERS
    + BACK_MATTER
)

# HEADER DETECTION LOGIC

def normalize_header(line: str) -> str:
    line = line.strip().lower()

    # Remove numbering like "1.", "1.1", "III", etc.
    line = re.sub(r'^[\divxIVX]+\.*\d*\s*', '', line)

    # Collapse spaced headers: "A B S T R A C T" → "abstract"
    if re.fullmatch(r'(?:[a-z]\s+){2,}[a-z]', line):
        line = line.replace(" ", "")

    # Remove trailing colon
    line = line.rstrip(':')

    return line


def is_header(line: str) -> bool:
    norm = normalize_header(line)

    # Header should be short (avoid normal sentences)
    if len(norm.split()) > 8:
        return False


    return norm in ALL_HEADERS


def segment_by_headings(text: str):
    sections = []
    current_section = "unknown"
    buffer = []
    for line in text.split('\n'):
        if is_header(line):
            header = normalize_header(line)

            if header in BACK_MATTER:
                break   

            if buffer:
                sections.append({
                    "section": current_section,
                    "text": " ".join(buffer).strip()
                })
                buffer = []

            current_section = header
        else:
            buffer.append(line)

    if buffer:
        sections.append({
            "section": current_section,
            "text": " ".join(buffer).strip()
        })

    return sections


def fallback_chunking(text: str, chunk_size: int = 900):
    words = text.split()
    chunks = []

    for i in range(0, len(words), chunk_size):
        chunk_text = " ".join(words[i:i + chunk_size])
        chunks.append({
            "section": "chunk",
            "text": chunk_text.strip()
        })

    return chunks


def segment_text(text: str):
    sections = segment_by_headings(text)

    CONTENT_SECTIONS = (
    FRONT_MATTER
    + INTRODUCTION_HEADERS
    + LITERATURE_HEADERS
    + METHODOLOGY_HEADERS
    + RESULTS_HEADERS
    + DISCUSSION_HEADERS
    + CONCLUSION_HEADERS
)


    header_sections = [
        s for s in sections if s["section"] in CONTENT_SECTIONS
    ]


    if len(header_sections) < 2:
        return fallback_chunking(text, chunk_size=300)


    return sections
