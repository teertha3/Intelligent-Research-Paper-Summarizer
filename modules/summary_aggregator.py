def aggregate_section_summaries(section_summaries):
    """
    section_summaries = {
        "school": [s1, s2, s3, ...],
        "ug": [s1, s2, s3, ...],
        "expert": [s1, s2, s3, ...]
    }
    """

    final_summaries = {}

    for level, summaries in section_summaries.items():
        final_summaries[level] = "\n".join(summaries)

    return final_summaries
