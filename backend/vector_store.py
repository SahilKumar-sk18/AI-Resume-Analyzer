import chromadb
from pathlib import Path
from uuid import uuid4

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# ChromaDB storage location
DB_DIR = BASE_DIR / "vector_db"

# Create persistent ChromaDB client
client = chromadb.PersistentClient(path=str(DB_DIR))

# Create or access collection
collection = client.get_or_create_collection(
    name="resume_chunks", metadata={"hnsw:space": "cosine"}
)


def split_text(text, chunk_size=120, overlap=25):
    """
    Divide resume text into smaller chunks.
    """

    words = text.split()

    chunks = []

    start = 0

    while start < len(words):

        end = start + chunk_size

        chunk = " ".join(words[start:end])

        if chunk.strip():
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def store_resume(resume_text, resume_id=None):
    """
    Split resume and store chunks in ChromaDB.
    """

    if not resume_text or not resume_text.strip():
        raise ValueError("Resume text is empty.")

    if resume_id is None:
        resume_id = str(uuid4())

    chunks = split_text(resume_text)

    # Remove previous chunks for this resume ID
    collection.delete(where={"resume_id": resume_id})

    ids = [f"{resume_id}_{i}" for i in range(len(chunks))]

    metadatas = [{"resume_id": resume_id, "chunk_index": i} for i in range(len(chunks))]

    # Store chunks and automatically generate embeddings
    collection.add(ids=ids, documents=chunks, metadatas=metadatas)

    print(f"Successfully stored {len(chunks)} chunks!")

    return resume_id


def search_resume(query, resume_id=None, top_k=3):
    """
    Search for relevant resume chunks.
    """

    if collection.count() == 0:
        return []

    total = collection.count()
    number_of_results = min(top_k, total)

    search_arguments = {"query_texts": [query], "n_results": number_of_results}

    if resume_id:
        search_arguments["where"] = {"resume_id": resume_id}

    results = collection.query(**search_arguments)

    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]
    distances = results.get("distances", [[]])[0]

    output = []

    for document, metadata, distance in zip(documents, metadatas, distances):
        output.append({"text": document, "metadata": metadata, "distance": distance})

    return output
