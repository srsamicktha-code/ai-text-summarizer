from llm_handler import generate_summary
from text_processor import clean_text, count_words

SUMMARY_FORMATS = {

    "short": """
    Create a brief summary containing only the main idea
    and the most essential information.
    Keep the summary concise.
    """,

    "medium": """
    Include the main ideas and important supporting details.
    Explain the central concepts clearly without unnecessary
    repetition.
    """,

    "detailed": """
    Provide a comprehensive summary covering all important
    information, explanations, key concepts, arguments,
    examples and conclusions present in the source.
    Preserve important details without repeating content.
    """

}

def split_into_chunks(text, max_words=2500, overlap=150):

    words = text.split()

    if len(words) <= max_words:
        return [text]

    chunks = []

    start = 0

    while start < len(words):

        end = min(start + max_words, len(words))

        chunk = " ".join(words[start:end])

        chunks.append(chunk)

        if end == len(words):
            break

        start = end - overlap

    return chunks

def create_section_summary(chunk, length):

    prompt = f"""
You are an accurate academic text summarization assistant.

Summarize the following section of a source document.

STRICT RULES:

1. Use only information from the provided section.
2. Never invent facts, examples, statistics or explanations.
3. Do not introduce external knowledge.
4. Preserve the original meaning.
5. Retain important names, concepts and facts.
6. Avoid unnecessary repetition.
7. Do not add conclusions that are not supported by the source.

SUMMARY REQUIREMENTS:

{SUMMARY_FORMATS[length]}

SOURCE SECTION:

{chunk}

Generate the section summary.
"""

    return generate_summary(prompt)

def create_final_summary(section_summaries, length):

    combined_text = "\n\n".join(section_summaries)

    prompt = f"""
You are an expert academic summarization assistant.

The following content contains summaries of different
sections of one original document.

Your task is to combine them into one coherent final summary.

STRICT RULES:

1. Use only information contained in these section summaries.
2. Do not introduce outside information.
3. Do not invent facts or explanations.
4. Preserve the relationships between important ideas.
5. Remove duplicate information.
6. Preserve important concepts and supporting details.
7. Do not lose essential information while combining sections.
8. Do not claim that the original document says something
   that is not supported by the provided section summaries.

FINAL SUMMARY FORMAT:

{SUMMARY_FORMATS[length]}

SECTION SUMMARIES:

{combined_text}

Produce one complete final summary.
"""

    return generate_summary(prompt)

def summarize_text(text, length="medium"):

    text = clean_text(text)

    if length not in SUMMARY_FORMATS:
        raise ValueError("Invalid summary format selected.")

    if count_words(text) < 20:
        raise ValueError("Please provide at least 20 words.")

    chunks = split_into_chunks(text)

    section_summaries = []

    for index, chunk in enumerate(chunks):

        print(
            f"Processing section {index + 1}/{len(chunks)}..."
        )

        section_summary = create_section_summary(
            chunk,
            length
        )

        if not section_summary.strip():
            raise RuntimeError(
                f"Could not summarize section {index + 1}."
            )

        section_summaries.append(section_summary)

    if len(section_summaries) == 1:

        return section_summaries[0].strip()

    print("Combining section summaries...")

    final_summary = create_final_summary(
        section_summaries,
        length
    )

    return final_summary.strip()