import os
import json

from dotenv import load_dotenv
from google import genai
from google.genai import types

# --------------------------------------------------
# 1. LOAD ENVIRONMENT VARIABLES
# --------------------------------------------------

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")


# --------------------------------------------------
# 2. INITIALIZE GEMINI CLIENT
# --------------------------------------------------

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found. Check your .env file.")

client = genai.Client(api_key=API_KEY)


# --------------------------------------------------
# 3. DEFAULT ANALYSIS STRUCTURE
# --------------------------------------------------


def get_empty_analysis():

    return {
        "candidate_name": "Not mentioned",
        "professional_summary": "",
        "technical_skills": [],
        "soft_skills": [],
        "education": [],
        "projects": [],
        "experience": [],
        "strengths": [],
        "weaknesses": [],
        "missing_skills": [],
        "improvement_suggestions": [],
        "recommended_projects": [],
        "job_match_percentage": 0,
        "final_feedback": "",
    }


# --------------------------------------------------
# 4. RESUME ANALYSIS FUNCTION
# --------------------------------------------------


def analyze_resume_with_gemini(resume_text, job_role):

    # Check input
    if not resume_text or not resume_text.strip():
        raise ValueError("Resume text is empty.")

    if not job_role or not job_role.strip():
        raise ValueError("Please provide a target job role.")

    prompt = f"""
You are an expert AI Resume Analyzer and Career Advisor.

Analyze the resume for the given target job role.

TARGET JOB ROLE:
{job_role}

RESUME CONTENT:
<resume>
{resume_text}
</resume>

Analyze the following:

1. Candidate profile and professional summary.
2. Technical skills.
3. Soft skills.
4. Education.
5. Projects and technologies used.
6. Work experience and internships.
7. Resume strengths.
8. Resume weaknesses.
9. Skills required for the target job but not evidenced in the resume.
10. Practical improvement suggestions.
11. Recommended projects to improve the candidate's profile.
12. Estimated job match percentage.

IMPORTANT RULES:

- Use only information supported by the resume for candidate details.
- Never invent education, skills, projects or experience.
- Compare the resume against typical requirements for the target role.
- Distinguish between a skill that is missing from the resume
  and a skill the candidate definitely does not possess.
- Give practical and beginner-friendly suggestions.
- The match percentage is an approximate assessment,
  not an official ATS score.
- Return valid JSON only.
- Use empty arrays when information is unavailable.

Return this exact JSON structure:

{{
    "candidate_name": "Candidate name",
    "professional_summary": "Short summary",

    "technical_skills": [],
    "soft_skills": [],

    "education": [],

    "projects": [
        {{
            "name": "Project name",
            "description": "Project description",
            "technologies": []
        }}
    ],

    "experience": [],

    "strengths": [],
    "weaknesses": [],

    "missing_skills": [],

    "improvement_suggestions": [],

    "recommended_projects": [],

    "job_match_percentage": 0,

    "final_feedback": "Overall feedback"
}}
"""

    try:

        # --------------------------------------------------
        # 5. SEND RESUME TO GEMINI
        # --------------------------------------------------

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0.2,
                response_mime_type="application/json",
                max_output_tokens=4096,
            ),
        )

        # --------------------------------------------------
        # 6. GET GEMINI RESPONSE
        # --------------------------------------------------

        response_text = response.text

        if not response_text:
            raise ValueError("Gemini returned an empty response.")

        # Convert JSON response into Python dictionary
        analysis = json.loads(response_text)

        # --------------------------------------------------
        # 7. VALIDATE AND NORMALIZE RESULT
        # --------------------------------------------------

        if not isinstance(analysis, dict):
            raise ValueError("Gemini response is not a JSON object.")

        result = get_empty_analysis()

        for key in result:
            if key in analysis:
                result[key] = analysis[key]

        # Ensure list fields are lists
        list_fields = [
            "technical_skills",
            "soft_skills",
            "education",
            "projects",
            "experience",
            "strengths",
            "weaknesses",
            "missing_skills",
            "improvement_suggestions",
            "recommended_projects",
        ]

        for field in list_fields:
            if not isinstance(result[field], list):
                result[field] = []

        # Ensure match score is between 0 and 100
        try:
            score = int(result["job_match_percentage"])
            result["job_match_percentage"] = max(0, min(100, score))
        except (ValueError, TypeError):
            result["job_match_percentage"] = 0

        print("Resume analyzed successfully!")

        return result

    except json.JSONDecodeError:
        print("Error: Gemini returned invalid JSON.")
        return None

    except Exception as error:
        print("Gemini Analysis Error:", error)
        return None
