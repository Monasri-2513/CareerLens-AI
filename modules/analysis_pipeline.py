
from modules.resume_parser import extract_text_from_pdf
from modules.jd_parser import parse_job_description
from modules.skill_extractor import extract_skills
from modules.embedding_engine import calculate_similarity
from modules.matching_engine import match_skills
from modules.scoring_engine import calculate_compatibility_score
from modules.llm_analyzer import analyze_resume
from modules.roadmap_generator import generate_learning_roadmap
from modules.report_generator import generate_report


def analyze_resume_job(resume_file, job_description):

    # 1. Extract resume text
    resume_text, error = extract_text_from_pdf(resume_file)

    if error:
        raise ValueError(error)

    # 2. Parse job description
    parsed_jd, error = parse_job_description(job_description)

    if error:
        raise ValueError(error)

    # 3. Extract skills from both documents
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(parsed_jd["cleaned_text"])

    # 4. Match skills
    match_results = match_skills(
        resume_skills,
        jd_skills
    )

    # 5. Calculate semantic similarity
    semantic_score = calculate_similarity(
        resume_text,
        parsed_jd["cleaned_text"]
    )

    # 6. Calculate compatibility score
    score_results = calculate_compatibility_score(
        match_results["skill_match_percentage"],
        semantic_score
    )

    # 7. Generate AI analysis
    ai_analysis, ai_error = analyze_resume(
        resume_text,
        job_description,
        match_results["matched_skills"],
        match_results["missing_skills"]
    )

    # 8. Generate learning roadmap
    roadmap = generate_learning_roadmap(
        match_results["missing_skills"]
    )

    # 9. Generate final report
    report = generate_report(
        score_results,
        match_results,
        semantic_score,
        ai_analysis,
        roadmap
    )

    return {
        "resume_text": resume_text,
        "parsed_jd": parsed_jd,
        "resume_skills": resume_skills,
        "jd_skills": jd_skills,
        "match_results": match_results,
        "semantic_score": semantic_score,
        "score_results": score_results,
        "ai_analysis": ai_analysis,
        "ai_error": ai_error,
        "roadmap": roadmap,
        "report": report
    }
