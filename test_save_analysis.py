from backend.save_analysis import save_analysis

# Sample Gemini analysis
sample_analysis = {
    "candidate_name": "Rahul Sharma",
    "professional_summary": "Computer Science graduate interested in Python development.",
    "technical_skills": ["Python", "SQL", "HTML", "CSS"],
    "soft_skills": ["Communication", "Problem Solving"],
    "missing_skills": ["Flask", "Django", "REST API"],
    "job_match_percentage": 75,
    "improvement_suggestions": [
        "Learn Flask framework.",
        "Practice Python DSA problems.",
        "Build REST API projects.",
    ],
}

candidate_id = save_analysis(
    analysis=sample_analysis,
    resume_filename="rahul_resume.pdf",
    target_role="Python Developer",
)

if candidate_id:
    print("Test completed successfully!")
else:
    print("Test failed.")
