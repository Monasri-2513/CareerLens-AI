
from modules.jd_parser import parse_job_description
from modules.skill_extractor import extract_skills
from modules.embedding_engine import calculate_similarity
from modules.matching_engine import match_skills
from modules.scoring_engine import calculate_compatibility_score


def compare_job_descriptions(resume_text, job_descriptions):
    """
    Compare one resume against multiple job descriptions.
    """

    comparison_results = []

    for job_title, description in job_descriptions.items():

        jd_data, error = parse_job_description(description)

        if error:
            continue

        jd_text = jd_data["cleaned_text"]

        jd_skills = extract_skills(jd_text)
        resume_skills = extract_skills(resume_text)

        match_results = match_skills(
            resume_skills,
            jd_skills
        )

        semantic_score = calculate_similarity(
            resume_text,
            jd_text
        )

        score_results = calculate_compatibility_score(
            match_results["skill_match_percentage"],
            semantic_score
        )

        comparison_results.append({
            "job_title": job_title,
            "compatibility_score": score_results[
                "compatibility_score"
            ],
            "category": score_results["category"],
            "matched_skills": match_results["matched_skills"],
            "missing_skills": match_results["missing_skills"]
        })

    # Highest compatibility score first
    comparison_results.sort(
        key=lambda item: item["compatibility_score"],
        reverse=True
    )

    return comparison_results
