import time

from backend.vector_store import store_resume, search_resume
from backend.llm_analyzer import analyze_resume_with_gemini


def analyze_resume_with_rag(resume_text, job_role):

    # Step 1: Store resume
    print("\n1. Storing resume in ChromaDB...")

    resume_id = store_resume(resume_text)

    # Step 2: Retrieve relevant information
    print("\n2. Retrieving relevant information...")

    query = (
        f"Technical skills, education, projects and experience "
        f"relevant to a {job_role} role"
    )

    results = search_resume(query=query, resume_id=resume_id, top_k=5)

    if not results:
        raise ValueError("No relevant resume information found.")

    retrieved_context = "\n\n".join(result["text"] for result in results)

    print(f"Retrieved {len(results)} relevant chunks.")

    # Step 3: Gemini analysis with automatic retries
    print("\n3. Sending retrieved information to Gemini...")

    analysis = None

    for attempt in range(1, 4):

        print(f"Gemini attempt {attempt}/3...")

        analysis = analyze_resume_with_gemini(
            resume_text=retrieved_context, job_role=job_role
        )

        if analysis:
            break

        if attempt < 3:
            wait_time = attempt * 5

            print(f"Gemini unavailable. Retrying in {wait_time} seconds...")

            time.sleep(wait_time)

    if not analysis:
        print("\nGemini is still unavailable. Please try again later.")
        return None

    print("\n4. RAG analysis completed successfully!")

    return {
        "resume_id": resume_id,
        "retrieved_chunks": len(results),
        "analysis": analysis,
    }
