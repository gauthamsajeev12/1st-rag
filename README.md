🇮🇳 ConstitutionAI

AI-Powered Indian Constitution Question Answering System

ConstitutionRAG is a Retrieval-Augmented Generation (RAG) application designed to make the Indian Constitution easier to explore and understand.

It allows users to ask questions in natural language and receive context-aware answers grounded in the Indian Constitution document.

By combining semantic search, vector embeddings, and Large Language Models, the application retrieves relevant constitutional provisions and generates answers with source-page references.

✨ Features

* PDF Document Processing: Extracts text from the Indian Constitution PDF.
* Semantic Embeddings: Uses Sentence Transformers to convert document chunks into numerical vectors.
* FAISS Vector Search: Retrieves relevant constitutional passages using similarity search.
* Retrieval-Augmented Generation: Combines retrieved document context with LLM-generated responses.
* Google Gemini Integration: Uses Gemini API for context-aware answer generation.
* Source References: Includes relevant document page numbers in generated answers.
* Context-Grounded Responses: Instructs the model not to invent constitutional provisions or quotations.
* Interactive Chat Interface: Allows users to interact with the Constitution through a web-based interface.

🏗️ Architecture

             USER
               |
               v
        WEB INTERFACE
               |
               v
          CHATBOT
               |
               v
         USER QUESTION
               |
               v
       SENTENCE TRANSFORMER
               |
               v
        QUERY EMBEDDING
               |
               v
         FAISS SEARCH
               |
               v
      RELEVANT DOCUMENT CHUNKS
               |
               v
        CONTEXT ASSEMBLY
               |
               v
         GOOGLE GEMINI
               |
               v
       CONTEXTUAL ANSWER
               |
               v
       SOURCE PAGE REFERENCES
               |
               v
          USER RESPONSE

🛠️ Technology Stack

Component	Technology
Programming Language	Python
Embedding Model	all-MiniLM-L6-v2
Embedding Framework	Sentence Transformers
Vector Search	FAISS
Numerical Operations	NumPy
Language Model	Google Gemini
Document Processing	PDF
Frontend	HTML, CSS, JavaScript
Configuration	Python dotenv

⚙️ How It Works

1. Document Ingestion

The Indian Constitution PDF is processed to extract its textual content.

2. Text Chunking

The extracted content is divided into smaller chunks to support efficient semantic retrieval.

3. Embedding Generation

Sentence Transformers generates numerical vector representations of the document chunks using all-MiniLM-L6-v2.

4. Vector Indexing

FAISS stores the generated embeddings and enables similarity-based retrieval.

5. Query Processing

When a user asks a question, the same embedding model converts the query into a vector representation.

6. Semantic Retrieval

FAISS searches the vector index and retrieves the most relevant document chunks.

7. Answer Generation

The retrieved context is passed to Google Gemini along with the user’s question.

The model generates a response based on the supplied constitutional content.

8. Source References

Retrieved document page numbers are included in the context to help identify the relevant source material.

📁 Project Structure

ConstitutionRAG/
│
├── documents/
│   └── constitution.pdf
│
├── vector_store/
│   ├── constitution.index
│   └── chunks.json
│
├── static/
│   ├── script.js
│   └── style.css
│
├── templates/
│   └── index.html
│
├── chatbot.py
├── ingest.py
├── main.py
├── .gitignore
└── README.md

🚀 Installation and Setup

Prerequisites

* Python 3.10+
* Google Gemini API key
* Git

1. Clone the Repository

git clone https://github.com/gauthamsajeev12/1st-rag.git
cd 1st-rag

2. Create a Virtual Environment

python -m venv venv

Activate it:

macOS / Linux

source venv/bin/activate

Windows

venv\Scripts\activate

3. Install Dependencies

Install the required packages:

pip install google-genai sentence-transformers faiss-cpu numpy python-dotenv pymupdf

Install any additional dependencies required by the application.

4. Configure Environment Variables

Create a .env file in the project root:

GEMINI_API_KEY=your_gemini_api_key

Never commit your API key to GitHub.

5. Generate the Vector Index

Run the ingestion script:

python ingest.py

This processes the Constitution PDF and generates the vector index and chunk metadata.

6. Start the Application

python main.py

Open the local application address displayed in your terminal.

🔍 Example Questions

Users can explore the Indian Constitution through questions such as:

* What are the Fundamental Rights?
* Explain Article 21.
* What does Article 14 guarantee?
* What are the constitutional provisions regarding freedom of speech?
* What are the Directive Principles of State Policy?

Answers are generated using retrieved document context and include source-page references.

🔐 Responsible AI

ConstitutionRAG is designed to provide document-grounded information.

Its prompting strategy instructs the language model to:

* Answer using the retrieved constitutional context.
* Avoid inventing constitutional provisions.
* Distinguish constitutional text from explanations.
* Identify when retrieved information is insufficient.
* Provide relevant source-page references.

The generated responses should be treated as informational assistance, not legal advice.

🎯 Project Objectives

* Explore practical applications of Retrieval-Augmented Generation.
* Improve accessibility to constitutional information.
* Implement semantic document retrieval.
* Integrate vector databases with Large Language Models.
* Reduce unsupported responses through context-grounded generation.

🔮 Future Improvements

* Support multiple legal and government documents.
* Implement hybrid search.
* Introduce reranking for improved retrieval relevance.
* Add article-level citations.
* Compare different embedding models.
* Evaluate retrieval accuracy and response quality.

👨‍💻 Author

Gautham Sajeev

Computer Science and Engineering

GitHub: @gauthamsajeev12

⸻

Making constitutional knowledge more accessible through Generative AI and Retrieval-Augmented Generation.
