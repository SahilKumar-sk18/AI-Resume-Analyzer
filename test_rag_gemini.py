from backend.rag_pipeline import analyze_resume_with_rag

sample_resume = """
Name: Rahul Sharma

Education:
B.Tech Computer Science.

Technical Skills:
Python, SQL, HTML, CSS, JavaScript.

Projects:
Student Management System using Python and MySQL.
Portfolio Website using HTML, CSS and JavaScript.

Experience:
Fresher.
"""

job_role = "Python Developer"

print("Starting AI Resume Analyzer with RAG...")

result = analyze_resume_with_rag(resume_text=sample_resume, job_role=job_role)

if result and result["analysis"]:

    analysis = result["analysis"]

    print("\n===== RAG + GEMINI ANALYSIS =====")

    print("\nResume ID:", result["resume_id"])

    print("\nRetrieved Chunks:", result["retrieved_chunks"])

    print("\nCandidate:", analysis["candidate_name"])

    print("\nTechnical Skills:")
    print(analysis["technical_skills"])

    print("\nMissing Skills:")
    print(analysis["missing_skills"])

    print("\nStrengths:")
    print(analysis["strengths"])

    print("\nJob Match:")
    print(analysis["job_match_percentage"], "%")

    print("\nImprovement Suggestions:")
    print(analysis["improvement_suggestions"])

else:
    print("Analysis failed.")
