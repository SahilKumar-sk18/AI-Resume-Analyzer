from backend.database import get_connection

import os

from flask import Flask, render_template, request
from werkzeug.utils import secure_filename

from backend.resume_parser import extract_resume_text
from backend.rag_pipeline import analyze_resume_with_rag
from backend.save_analysis import save_analysis

app = Flask(__name__)

# Project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Upload configuration
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
ALLOWED_EXTENSIONS = {"pdf"}

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024  # 10 MB

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    # Get uploaded resume
    if "resume" not in request.files:
        return render_template("index.html", error="Please upload a resume.")

    file = request.files["resume"]

    # Get target job role
    job_role = request.form.get("job_role", "").strip()

    if not file or file.filename == "":
        return render_template("index.html", error="Please select a PDF file.")

    if not job_role:
        return render_template("index.html", error="Please enter your target job role.")

    if not allowed_file(file.filename):
        return render_template("index.html", error="Only PDF files are allowed.")

    # Secure uploaded filename
    filename = secure_filename(file.filename)

    if not filename:
        return render_template("index.html", error="Invalid filename.")

    # Save PDF
    pdf_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)

    try:
        file.save(pdf_path)

        # Step 1: Extract resume text
        print("Extracting resume text...")

        resume_text, error = extract_resume_text(pdf_path)

        if error:
            return render_template("index.html", error=error)

        # Step 2: RAG + Gemini analysis
        print("Starting AI resume analysis...")

        rag_result = analyze_resume_with_rag(resume_text=resume_text, job_role=job_role)

        if not rag_result or not rag_result.get("analysis"):
            return render_template(
                "index.html", error="AI analysis failed. Please try again later."
            )

        analysis = rag_result["analysis"]

        # Step 3: Save analysis in MySQL
        print("Saving analysis in MySQL...")

        candidate_id = save_analysis(
            analysis=analysis, resume_filename=filename, target_role=job_role
        )

        if not candidate_id:
            return render_template(
                "index.html", error="Analysis completed, but saving to database failed."
            )

        # Step 4: Display result
        return render_template(
            "result.html",
            analysis=analysis,
            candidate_id=candidate_id,
            resume_filename=filename,
            job_role=job_role,
            retrieved_chunks=rag_result["retrieved_chunks"],
        )

    except Exception as error:
        print("Application Error:", error)

        return render_template(
            "index.html", error="Something went wrong. Please check the terminal."
        )


@app.errorhandler(413)
def file_too_large(error):
    return (
        render_template(
            "index.html", error="File is too large. Maximum allowed size is 10 MB."
        ),
        413,
    )


@app.route("/dashboard")
def dashboard():

    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        # Total resumes
        cursor.execute("""
            SELECT COUNT(*) AS total_candidates
            FROM candidates
        """)
        total_candidates = cursor.fetchone()["total_candidates"]

        # Average job match
        cursor.execute("""
            SELECT COALESCE(ROUND(AVG(job_match_percentage), 1), 0)
            AS average_match
            FROM candidates
        """)
        average_match = cursor.fetchone()["average_match"]

        # Candidate history
        cursor.execute("""
            SELECT candidate_id, candidate_name,
                   resume_filename, target_role,
                   job_match_percentage, analysis_date
            FROM candidates
            ORDER BY candidate_id DESC
            LIMIT 20
        """)
        candidates = cursor.fetchall()

        # Skill statistics
        cursor.execute("""
            SELECT skill_type, COUNT(*) AS total
            FROM skills
            GROUP BY skill_type
        """)
        skill_stats = cursor.fetchall()

        # Chart data
        cursor.execute("""
            SELECT candidate_name, job_match_percentage
            FROM candidates
            ORDER BY candidate_id DESC
            LIMIT 10
        """)
        chart_data = cursor.fetchall()

        return render_template(
            "dashboard.html",
            total_candidates=total_candidates,
            average_match=average_match,
            candidates=candidates,
            skill_stats=skill_stats,
            chart_data=chart_data,
        )

    except Exception as error:
        print("Dashboard Error:", error)
        return f"Dashboard error: {error}", 500

    finally:
        if cursor:
            cursor.close()

        if connection:
            connection.close()


# Keep this at the very bottom of app.py
if __name__ == "__main__":
    app.run(debug=True)
