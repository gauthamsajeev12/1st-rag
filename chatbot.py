import os
import json
import faiss
import numpy as np

from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
from google import genai

load_dotenv()

# Configuration
STORE_PATH = "vector_store"
TOP_K = 6

# Load embedding model
print("Loading embedding model...")

embedding_model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

# Load vector index
index = faiss.read_index(
    f"{STORE_PATH}/constitution.index"
)

# Load chunk metadata
with open(
    f"{STORE_PATH}/chunks.json",
    "r",
    encoding="utf-8"
) as file:
    chunks = json.load(file)

# Configure Gemini
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Set GEMINI_API_KEY in your .env file")

client = genai.Client(api_key=api_key)


def retrieve_documents(question):
    query_embedding = embedding_model.encode(
        [question],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    query_embedding = np.asarray(
        query_embedding,
        dtype="float32"
    )

    scores, indices = index.search(
        query_embedding,
        TOP_K
    )

    results = []

    for score, idx in zip(scores[0], indices[0]):
        if idx < 0:
            continue

        result = chunks[int(idx)].copy()
        result["score"] = float(score)

        results.append(result)

    return results


def generate_answer(question):
    retrieved_chunks = retrieve_documents(question)
    print("\n========== RETRIEVAL DEBUG ==========")
    print(f"Question: {question}")

    for i, chunk in enumerate(retrieved_chunks, start=1):
        print(f"\n--- Chunk {i} ---")
        print(f"Page: {chunk['page']}")
        print(f"Similarity: {chunk.get('score', 'N/A')}")
        print(f"Text: {chunk['text'][:500]}")

    print("=====================================\n")
    if not retrieved_chunks:
        return "I couldn't find relevant information in the document."

    context_parts = []

    for i, chunk in enumerate(retrieved_chunks, start=1):
        context_parts.append(
            f"[Source {i}: page {chunk['page']}]\n"
            f"{chunk['text']}"
        )

    context = "\n\n".join(context_parts)

    prompt = f"""
You are an assistant that answers questions about the
Indian Constitution.

Rules:
1. Answer using the supplied context.
2. Do not invent constitutional provisions or quotations.
3. If the context does not contain enough information,
   say that you could not find sufficient information
   in the retrieved document.
4. Clearly distinguish direct constitutional text
   from your own explanation.
5. Cite the source page numbers used in your answer.
6. Be clear when a question requires interpretation
   beyond the supplied text.

Retrieved context:
{context}

User question:
{question}

Answer:
"""

    print("\n[DEBUG] Sending request to Gemini...")

    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt,
        config = {

            "max_output_tokens": 350,

            "temperature": 0.2

        }
        )

        print("[DEBUG] Gemini response received.")

        answer = response.text

        if not answer:
            return "Gemini returned an empty response."

        return answer

    except Exception as error:
        print(f"[ERROR] Gemini API failed: {error}")
        return f"Could not generate an answer: {error}"




if __name__ == "__main__":
    print("\n🇮🇳 Constitution RAG Chatbot")
    print("Type 'exit' to quit.\n")

    while True:
        question = input("You: ").strip()

        if question.lower() in {"exit", "quit"}:
            break

        if not question:
            continue

        try:
            answer = generate_answer(question)

            print("\nAssistant:")
            print(answer)
            print()

        except Exception as error:
            print(f"Error: {error}")