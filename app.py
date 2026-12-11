
import streamlit as st

from modules.analysis_pipeline import analyze_resume_job


# --------------------------------------------------
# 1. Page configuration
# --------------------------------------------------

st.set_page_config(
    page_title="CareerLens AI",
    page_icon="🎯",
    layout="wide"
)


# --------------------------------------------------
# 2. Application heading
# --------------------------------------------------

st.title("🎯 CareerLens AI")

st.subheader(
    "AI-Powered Resume and Job Description Analyzer"
)

st.write(
    """
    Upload your resume and provide a job description.
    CareerLens AI analyzes your skills, calculates compatibility,
    identifies skill gaps, and generates personalized recommendations.
    """
)

st.divider()


# --------------------------------------------------
# 3. Resume upload
# --------------------------------------------------

st.header("1. Upload Your Resume")

resume = st.file_uploader(
    "Upload your resume in PDF format",
    type=["pdf"]
)


# --------------------------------------------------
# 4. Job description input
# --------------------------------------------------

st.header("2. Enter Job Description")

job_description = st.text_area(
    "Paste the complete job description here",
    height=250,
    placeholder="Paste the job description..."
)


# --------------------------------------------------
# 5. Analyze button
# --------------------------------------------------

if st.button("Analyze My Resume", type="primary"):

    if resume is None:

        st.warning("Please upload your resume first.")

    elif not job_description.strip():

        st.warning("Please enter a job description.")

    else:

        try:

            with st.spinner(
                "Analyzing your resume... This may take a moment."
            ):

                results = analyze_resume_job(
                    resume,
                    job_description
                )

            st.success("Resume analysis completed!")

            st.divider()


            # --------------------------------------------------
            # 6. Compatibility analysis
            # --------------------------------------------------

            st.header("3. Compatibility Analysis")

            score_results = results["score_results"]
            match_results = results["match_results"]

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "Compatibility Score",
                    f"{score_results['compatibility_score']}%"
                )

            with col2:

                st.metric(
                    "Skill Match",
                    f"{match_results['skill_match_percentage']}%"
                )

            with col3:

                st.metric(
                    "Semantic Similarity",
                    f"{results['semantic_score']}%"
                )

            st.subheader(
                f"Overall Result: {score_results['category']}"
            )

            st.progress(
                min(
                    max(
                        score_results["compatibility_score"] / 100,
                        0.0
                    ),
                    1.0
                )
            )

            st.caption(
                "The compatibility score combines skill matching "
                "and semantic similarity."
            )

            st.divider()


            # --------------------------------------------------
            # 7. Intelligent skill analysis
            # --------------------------------------------------

            st.header("4. Intelligent Skill Analysis")

            # Exact matches
            st.subheader("✅ Exact Matches")

            exact_matches = match_results.get(
                "exact_matches", []
            )

            if exact_matches:

                for skill in exact_matches:
                    st.markdown(f"- {skill}")

            else:

                st.info("No exact matches identified.")


            # Equivalent matches
            st.subheader("🔄 Equivalent Matches")

            equivalent_matches = match_results.get(
                "equivalent_matches", []
            )

            if equivalent_matches:

                for item in equivalent_matches:

                    st.markdown(
                        f"- **{item['resume_skill']}** "
                        f"matches **{item['job_description_skill']}**"
                    )

            else:

                st.info("No equivalent matches identified.")


            # Related skills
            st.subheader("🔗 Related Skills")

            related_matches = match_results.get(
                "related_matches", []
            )

            if related_matches:

                for item in related_matches:

                    st.markdown(
                        f"- **{item['related_resume_skill']}** "
                        f"is related to "
                        f"**{item['job_description_skill']}**"
                    )

            else:

                st.info("No related skills identified.")


            # Missing skills
            st.subheader("❌ Missing Skills")

            missing_skills = match_results.get(
                "missing_skills", []
            )

            if missing_skills:

                for skill in missing_skills:
                    st.markdown(f"- {skill}")

            else:

                st.success("No missing skills identified!")


            # Additional skills
            st.subheader("⭐ Additional Skills")

            extra_skills = match_results.get(
                "extra_skills", []
            )

            if extra_skills:

                for skill in extra_skills:
                    st.markdown(f"- {skill}")

            else:

                st.info("No additional skills identified.")

            st.divider()


            # --------------------------------------------------
            # 8. AI-powered resume feedback
            # --------------------------------------------------

            st.header("5. AI-Powered Resume Feedback")

            ai_analysis = results.get("ai_analysis")
            ai_error = results.get("ai_error")

            if ai_error:

                st.warning(
                    f"AI analysis could not be generated: {ai_error}"
                )

            elif ai_analysis:

                for section, content in ai_analysis.items():

                    heading = section.replace(
                        "_", " "
                    ).title()

                    st.subheader(heading)

                    if isinstance(content, list):

                        if content:

                            for item in content:
                                st.markdown(f"- {item}")

                        else:

                            st.info("No information available.")

                    elif isinstance(content, dict):

                        for key, value in content.items():

                            st.markdown(
                                f"**{key.replace('_', ' ').title()}:** "
                                f"{value}"
                            )

                    elif content is not None:

                        st.write(content)

            else:

                st.info("No AI feedback is available.")

            st.divider()


            # --------------------------------------------------
            # 9. Personalized learning roadmap
            # --------------------------------------------------

            st.header("6. Personalized Learning Roadmap")

            roadmap = results.get("roadmap")

            if roadmap:

                st.write(
                    "Follow this learning plan to improve the skills "
                    "identified as missing from your resume."
                )

                for index, item in enumerate(
                    roadmap, start=1
                ):

                    if not isinstance(item, dict):
                        st.write(item)
                        continue

                    week = item.get(
                        "week", f"Week {index}"
                    )

                    skills = item.get("skills", [])

                    priority = item.get(
                        "priority", "Medium"
                    )

                    objectives = item.get(
                        "learning_objectives", []
                    )

                    practice_tasks = item.get(
                        "practice_tasks", []
                    )

                    mini_projects = item.get(
                        "mini_projects", []
                    )

                    with st.expander(
                        f"📅 {week} | {priority} Priority",
                        expanded=(index == 1)
                    ):

                        # Skills
                        st.markdown("### Skills to Learn")

                        if skills:

                            for skill in skills:
                                st.markdown(f"- **{skill}**")

                        else:

                            st.info(
                                "No specific skill gaps identified."
                            )


                        # Learning objectives
                        st.markdown("### 🎯 Learning Objectives")

                        if objectives:

                            for objective in objectives:
                                st.markdown(f"- {objective}")

                        else:

                            st.info(
                                "No learning objectives available."
                            )


                        # Practical exercises
                        st.markdown("### 📝 Practical Exercises")

                        if practice_tasks:

                            for task in practice_tasks:
                                st.markdown(f"- {task}")

                        else:

                            st.info(
                                "No practice exercises available."
                            )


                        # Mini projects
                        st.markdown("### 💡 Mini Projects")

                        if mini_projects:

                            for project in mini_projects:
                                st.markdown(f"- {project}")

                        else:

                            st.info(
                                "No mini-project suggestions available."
                            )

            else:

                st.info(
                    "No learning roadmap is available."
                )

            st.divider()


            # --------------------------------------------------
            # 10. Download analysis report
            # --------------------------------------------------

            st.header("7. Download Your Analysis Report")

            report = results.get("report")

            if report:

                st.download_button(
                    label="📥 Download Analysis Report",
                    data=report,
                    file_name="CareerLens_AI_Report.md",
                    mime="text/markdown"
                )

            else:

                st.warning(
                    "Report could not be generated."
                )


        except Exception as error:

            st.error(
                f"Analysis failed: {error}"
            )

            st.exception(error)


# --------------------------------------------------
# 11. Footer
# --------------------------------------------------

st.divider()

st.caption(
    "CareerLens AI | Intelligent Resume and Job Description Analysis"
)
