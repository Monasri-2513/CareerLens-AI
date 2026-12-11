
# Equivalent skills have the same practical meaning.
# Related skills are useful connections, but are NOT exact matches.

EQUIVALENT_SKILL_GROUPS = [
    {"Customer Retention", "Client Retention"},
    {"Customer Onboarding", "Client Onboarding"},
    {"Customer Relationship Management", "CRM"},
    {"Net Revenue Retention", "NRR"},
    {"Gross Revenue Retention", "GRR"},
    {"Annual Recurring Revenue", "ARR"},
    {"Monthly Recurring Revenue", "MRR"},
    {"Customer Lifetime Value", "CLV", "LTV"},
    {"Customer Acquisition Cost", "CAC"},
    {"REST API", "REST APIs", "RESTful API"},
    {"Cross-selling", "Cross Selling"},
    {"Google Analytics 4", "GA4"},
    {"React", "React.js"},
    {"JavaScript", "JS"},
]

# Related skills are suggestions, not confirmed matches.
RELATED_SKILLS = {
    "Account Management": [
        "Customer Success",
        "Relationship Management",
    ],
    "Customer Success": [
        "Customer Retention",
        "Customer Experience",
    ],
    "Customer Retention": [
        "Customer Success",
        "Relationship Management",
    ],
    "Customer Onboarding": [
        "Customer Success",
        "Customer Experience",
    ],
    "NRR": [
        "Customer Retention",
        "ARR",
    ],
    "Power BI": [
        "Data Analysis",
    ],
    "Tableau": [
        "Data Analysis",
    ],
}


def normalize_skill(skill):
    """Convert equivalent skill names into one standard name."""

    cleaned_skill = skill.strip().lower()

    for group in EQUIVALENT_SKILL_GROUPS:
        normalized_group = {
            item.lower() for item in group
        }

        if cleaned_skill in normalized_group:
            return sorted(group, key=str.lower)[0].lower()

    return cleaned_skill


def match_skills(resume_skills, jd_skills):
    """
    Compare resume skills with job description skills.

    Identifies:
    1. Exact matches
    2. Equivalent matches
    3. Related skills
    4. Missing skills
    5. Additional resume skills

    Related skills are not counted as confirmed matches.
    """

    resume_lookup = {
        normalize_skill(skill): skill
        for skill in resume_skills
    }

    jd_lookup = {
        normalize_skill(skill): skill
        for skill in jd_skills
    }

    resume_keys = set(resume_lookup)
    jd_keys = set(jd_lookup)

    common_keys = resume_keys.intersection(jd_keys)

    exact_matches = []
    equivalent_matches = []

    for key in sorted(common_keys):

        resume_skill = resume_lookup[key]
        jd_skill = jd_lookup[key]

        if resume_skill.lower() == jd_skill.lower():

            exact_matches.append(jd_skill)

        else:

            equivalent_matches.append({
                "job_description_skill": jd_skill,
                "resume_skill": resume_skill,
            })

    matched_skills = sorted(
        exact_matches
        + [
            item["job_description_skill"]
            for item in equivalent_matches
        ],
        key=str.lower
    )

    unmatched_jd_keys = jd_keys - common_keys

    missing_skills = sorted(
        [
            jd_lookup[key]
            for key in unmatched_jd_keys
        ],
        key=str.lower
    )

    extra_skills = sorted(
        [
            resume_lookup[key]
            for key in resume_keys - common_keys
        ],
        key=str.lower
    )

    related_matches = []

    for missing_skill in missing_skills:

        possible_related = RELATED_SKILLS.get(
            missing_skill,
            []
        )

        for resume_skill in resume_skills:

            if resume_skill in possible_related:

                related_matches.append({
                    "job_description_skill": missing_skill,
                    "related_resume_skill": resume_skill,
                })

    if jd_keys:

        skill_match_percentage = (
            len(common_keys) / len(jd_keys)
        ) * 100

    else:

        skill_match_percentage = 0.0

    return {
        "exact_matches": exact_matches,
        "equivalent_matches": equivalent_matches,
        "matched_skills": matched_skills,
        "related_matches": related_matches,
        "missing_skills": missing_skills,
        "extra_skills": extra_skills,
        "skill_match_percentage": round(
            skill_match_percentage, 2
        ),
    }
