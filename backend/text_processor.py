import re

def clean_text(text):

    if not isinstance(text, str):

        raise TypeError(
            "Input must be a string."
        )

    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    # Remove unnecessary control characters.
    text = re.sub(
        r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]",
        " ",
        text
    )

    # Normalize spaces and tabs.
    text = re.sub(
        r"[ \t]+",
        " ",
        text
    )

    # Remove excessive blank lines.
    text = re.sub(
        r"\n{3,}",
        "\n\n",
        text
    )

    return text.strip()

def count_words(text):

    if not text or not text.strip():
        return 0

    return len(text.split())