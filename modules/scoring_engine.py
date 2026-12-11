
def calculate_compatibility_score(
    skill_match_percentage,
    semantic_similarity
):
    """
    Calculate an explainable resume compatibility score.

    Skill match contributes 70%.
    Semantic similarity contributes 30%.
    """

    skill_score = max(
        0,
        min(100, skill_match_percentage)
    )

    semantic_score = max(
        0,
        min(100, semantic_similarity)
    )

    final_score = (
        skill_score * 0.70
        + semantic_score * 0.30
    )

    if final_score >= 80:
        category = "Strong Match"
    elif final_score >= 60:
        category = "Good Match"
    elif final_score >= 40:
        category = "Partial Match"
    else:
        category = "Low Match"

    return {
        "compatibility_score": round(final_score, 2),
        "category": category,
        "skill_contribution": round(
            skill_score * 0.70, 2
        ),
        "semantic_contribution": round(
            semantic_score * 0.30, 2
        )
    }
