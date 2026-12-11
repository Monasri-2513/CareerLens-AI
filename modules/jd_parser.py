
from utils.text_cleaner import clean_text


def parse_job_description(job_description):
    """
    Process and prepare a job description
    for further analysis.
    """

    if not job_description or not job_description.strip():
        return None, "Please provide a job description."

    cleaned_description = clean_text(job_description)

    words = cleaned_description.split()

    parsed_data = {
        "original_text": job_description,
        "cleaned_text": cleaned_description,
        "word_count": len(words)
    }

    return parsed_data, None
