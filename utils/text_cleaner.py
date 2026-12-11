
import re


def clean_text(text):
    """
    Clean unnecessary spaces and formatting
    while preserving meaningful text.
    """

    if not text:
        return ""

    # Replace multiple spaces and line breaks
    text = re.sub(r"\s+", " ", text)

    # Remove unwanted characters
    text = re.sub(r"[^\w\s.,;:()/%+\-#]", "", text)

    return text.strip()
