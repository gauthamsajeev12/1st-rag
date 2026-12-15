import fitz
import json
import os
import faiss
import numpy as np

from sentence_transformers import SentenceTransformer

PDF_PATH = "documents/constitution.pdf"
STORE_PATH = "vector_store"

os.makedirs(STORE_PATH, exist_ok=True)

# Load the embedding model
print("Loading embedding model...")

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

# Extract text from PDF
print("Reading Constitution PDF...")

doc = fitz.open(PDF_PATH)

pages = []

for page_number, page in enumerate(doc, start=1):
    text = page.get_text("text").strip()

    if text:
        pages.append({
            "page": page_number,
            "text": text
        })

# Split text into chunks
def chunk_text(text, chunk_size=180, overlap=40):
    words = text.split()
    chunks = []

    start = 0

    while start < len(words):
        end = min(start + chunk_size, len(words))

        chunks.append(" ".join(words[start:end]))

        if end == len(words):
            break

        start = end - overlap

    return chunks


chunks = []

for page in pages:
    page_chunks = chunk_text(page["text"])

    for chunk in page_chunks:
        chunks.append({
            "text": chunk,
            "page": page["page"],
            "source": "constitution.pdf"
        })

print(f"Total chunks created: {len(chunks)}")

if not chunks:
    raise ValueError(
        "No text extracted. Check whether the PDF is searchable."
    )

# Generate embeddings
print("Generating embeddings...")

texts = [chunk["text"] for chunk in chunks]

embeddings = model.encode(
    texts,
    convert_to_numpy=True,
    normalize_embeddings=True,
    show_progress_bar=True
)

embeddings = np.asarray(embeddings, dtype="float32")

# Create FAISS index
dimension = embeddings.shape[1]

index = faiss.IndexFlatIP(dimension)

index.add(embeddings)

# Save index and metadata
faiss.write_index(
    index,
    f"{STORE_PATH}/constitution.index"
)

with open(
    f"{STORE_PATH}/chunks.json",
    "w",
    encoding="utf-8"
) as file:
    json.dump(chunks, file, ensure_ascii=False, indent=2)

print("Ingestion completed successfully!")
print(f"Total indexed chunks: {index.ntotal}")