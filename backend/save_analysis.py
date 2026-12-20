from backend.database import get_connection


def save_analysis(analysis, resume_filename, target_role):

    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        # 1. Save candidate details
        candidate_query = """
        INSERT INTO candidates (
            candidate_name,
            resume_filename,
            target_role,
            professional_summary,
            job_match_percentage
        )
        VALUES (%s, %s, %s, %s, %s)
        """

        candidate_values = (
            analysis.get("candidate_name", "Not mentioned"),
            resume_filename,
            target_role,
            analysis.get("professional_summary", ""),
            analysis.get("job_match_percentage", 0),
        )

        cursor.execute(candidate_query, candidate_values)

        candidate_id = cursor.lastrowid

        # 2. Save technical skills
        technical_skills = analysis.get("technical_skills", [])
        soft_skills = analysis.get("soft_skills", [])
        missing_skills = analysis.get("missing_skills", [])

        skill_records = []

        for skill in technical_skills:
            skill_records.append((candidate_id, str(skill), "Technical"))

        for skill in soft_skills:
            skill_records.append((candidate_id, str(skill), "Soft"))

        for skill in missing_skills:
            skill_records.append((candidate_id, str(skill), "Missing"))

        if skill_records:
            skill_query = """
            INSERT INTO skills (
                candidate_id,
                skill_name,
                skill_type
            )
            VALUES (%s, %s, %s)
            """

            cursor.executemany(skill_query, skill_records)

        # 3. Save improvement recommendations
        recommendations = analysis.get("improvement_suggestions", [])

        recommendation_records = [(candidate_id, str(item)) for item in recommendations]

        if recommendation_records:
            recommendation_query = """
            INSERT INTO recommendations (
                candidate_id,
                recommendation
            )
            VALUES (%s, %s)
            """

            cursor.executemany(recommendation_query, recommendation_records)

        # Commit all database changes
        connection.commit()

        print("Analysis saved successfully!")
        print("Candidate ID:", candidate_id)

        return candidate_id

    except Exception as error:

        if connection:
            connection.rollback()

        print("Database Save Error:", error)
        return None

    finally:

        if cursor:
            cursor.close()

        if connection:
            connection.close()
