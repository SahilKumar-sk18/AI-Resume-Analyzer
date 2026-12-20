
from backend.llm_analyzer import analyze_resume_with_gemini


# Sample resume for testing

sample_resume = """
Name: Rahul Sharma

Education:
B.Tech Computer Science

Technical Skills:
Python, SQL, HTML, CSS, JavaScript

Projects:

1. Student Management System
   Built using Python and MySQL.

2. Portfolio Website
   Built using HTML, CSS and JavaScript.

Experience:
Fresher
"""


# Target job role

job_role = "Python Developer"


# Call Gemini analyzer

result = analyze_resume_with_gemini(
    sample_resume,
    job_role
)


# Display analysis

if result:

    print("\n========== AI RESUME ANALYSIS ==========\n")

    print("Candidate Name:")
    print(result["candidate_name"])

    print("\nProfessional Summary:")
    print(result["professional_summary"])

    print("\nTechnical Skills:")
    print(result["technical_skills"])

    print("\nSoft Skills:")
    print(result["soft_skills"])

    print("\nMissing Skills:")
    print(result["missing_skills"])

    print("\nStrengths:")
    print(result["strengths"])

    print("\nWeaknesses:")
    print(result["weaknesses"])

    print("\nJob Match Percentage:")
    print(result["job_match_percentage"], "%")

    print("\nImprovement Suggestions:")
    print(result["improvement_suggestions"])

    print("\nFinal Feedback:")
    print(result["final_feedback"])

else:

    print("Resume analysis failed.")
