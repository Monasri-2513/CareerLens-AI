
import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel


load_dotenv()


class ResumeAnalysis(BaseModel):
    overall_assessment: str
    strengths: list[str]
    weaknesses: list[str]
    recommendations: list[str]
    interview_questions: list[str]


def generate_fallback_analysis(
    resume_text,
    job_description,
    matched_skills,
    missing_skills,
    reason
):
    """
    Generate useful resume feedback locally when Gemini is unavailable.
    This analysis is based only on the supplied text and skill lists.
    """

    strengths = [
        f"The resume demonstrates evidence of {skill}."
        for skill in matched_skills[:5]
    ]

    if not strengths:
        strengths.append(
            "The resume has been submitted for evaluation, "
            "but no matching skills were identified."
        )

    weaknesses = [
        f"The resume does not clearly demonstrate {skill}."
        for skill in missing_skills[:7]
    ]

    if not weaknesses:
        weaknesses.append(
            "No missing skills were identified by the skill matching system."
        )

    recommendations = [
        "Add relevant projects and practical experience that demonstrate "
        "the skills required by the job description.",
        "Use clear bullet points to explain responsibilities and measurable "
        "achievements.",
        "Include important job-related keywords only when they accurately "
        "represent your experience.",
        "Organize technical skills, projects, education and experience "
        "into clearly labelled resume sections."
    ]

    if missing_skills:
        recommendations.append(
            "Work on the missing skills identified in the analysis: "
            + ", ".join(missing_skills[:10])
            + "."
        )

    interview_questions = [
        "Tell me about yourself and your professional background.",
        "Which of your skills make you suitable for this position?",
        "Describe a challenging project you have worked on and how you "
        "handled it.",
        "How do you approach learning a new tool or technology?",
        "Why are you interested in this particular role?"
    ]

    overall_assessment = (
        "A local fallback analysis was generated because Gemini could "
        "not provide feedback. This assessment uses the available skill "
        "matching results and does not replace a full AI review. "
        f"Reason: {reason}"
    )

    return {
        "overall_assessment": overall_assessment,
        "strengths": strengths,
        "weaknesses": weaknesses,
        "recommendations": recommendations,
        "interview_questions": interview_questions
    }


def analyze_resume(
    resume_text,
    job_description,
    matched_skills,
    missing_skills
):
    """
    Generate resume feedback using Gemini.
    Automatically falls back to local analysis if Gemini fails.
    """

    api_key = os.getenv("GEMINI_API_KEY")

    model_name = os.getenv(
        "GEMINI_MODEL",
        "gemini-3.8-flash"
    )

    if not resume_text or not resume_text.strip():
        return None, "Resume text cannot be empty."

    if not job_description or not job_description.strip():
        return None, "Job description cannot be empty."

    matched_skills = matched_skills or []
    missing_skills = missing_skills or []

    if not api_key:
        fallback = generate_fallback_analysis(
            resume_text,
            job_description,
            matched_skills,
            missing_skills,
            "Gemini API key is missing."
        )
        return fallback, None

    prompt = f"""
You are an experienced resume reviewer.

Analyze the candidate's resume against the supplied job description.

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}

MATCHED SKILLS:
{matched_skills}

MISSING SKILLS:
{missing_skills}

Provide:
1. An overall assessment of suitability.
2. The candidate's strengths.
3. Weaknesses or areas needing improvement.
4. Specific and practical resume improvement suggestions.
5. Five relevant technical and HR interview questions.

Important rules:
- Be realistic and constructive.
- Never invent experience, qualifications, achievements or skills.
- Do not assume a missing skill is definitely absent from the
  candidate's actual abilities. It may simply be absent from the resume.
- Keep your assessment consistent with the supplied matching results.
- Base your feedback only on the supplied information.
"""

    last_error = None

    # Try Gemini up to two times.
    for attempt in range(2):
        try:
            with genai.Client(api_key=api_key) as client:
                response = client.models.generate_content(
                    model=model_name,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json",
                        response_schema=ResumeAnalysis,
                        temperature=0.3
                    )
                )

            analysis = response.parsed

            if analysis is not None:
                return analysis.model_dump(), None

            last_error = "Gemini did not return a valid analysis."

        except Exception as error:
            last_error = str(error)

            # Retry only temporary service or rate-limit errors.
            error_text = last_error.lower()

            temporary_error = any(
                code in error_text
                for code in ["503", "429", "500", "502", "504"]
            )

            if temporary_error and attempt == 0:
                time.sleep(2)
                continue

            break

    # Gemini failed: generate local feedback instead.
    fallback = generate_fallback_analysis(
        resume_text,
        job_description,
        matched_skills,
        missing_skills,
        last_error
    )

    return fallback, None
