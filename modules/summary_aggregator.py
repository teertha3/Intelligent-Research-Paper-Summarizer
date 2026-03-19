import re


def aggregate_section_summaries(section_summaries):
    """
    section_summaries format:
    {
        "school": [s1, s2, s3],
        "ug":     [s1, s2, s3],
        "expert": [s1, s2, s3]
    }
    """

    final_outputs = {}

    for level, summaries in section_summaries.items():

        # merge section summaries
        merged_text = " ".join(summaries)

        # split into sentences
        sentences = re.split(r'(?<=[.!?])\s+', merged_text)

        unique_sentences = []
        seen = set()

        for sent in sentences:

            clean = sent.strip()

            # normalize for duplicate detection
            norm = re.sub(r'\s+', ' ', clean.lower())

            if norm and norm not in seen:

                unique_sentences.append(clean)
                seen.add(norm)

        # limit sentence count depending on level
        sentence_limits = {
            "school": 6,
            "ug": 8,
            "expert": 10
        }

        limited = unique_sentences[:sentence_limits[level]]

        # final paragraph
        final_outputs[level] = " ".join(limited)

    return final_outputs