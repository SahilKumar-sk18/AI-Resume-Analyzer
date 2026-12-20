from backend.vector_store import store_resume, search_resume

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

Career Goal:
Become a Python Developer.
"""

# Store resume in ChromaDB
print("Storing resume in ChromaDB...")

resume_id = store_resume(sample_resume)

print("\nResume stored successfully!")
print("Resume ID:", resume_id)

# Search relevant information
query = "What programming skills does this candidate have?"

print("\nSearching ChromaDB...")

results = search_resume(query=query, resume_id=resume_id, top_k=3)

print("\n===== SEARCH RESULTS =====")

for i, result in enumerate(results, start=1):

    print(f"\nResult {i}:")
    print(result["text"])
    print("Distance:", result["distance"])
