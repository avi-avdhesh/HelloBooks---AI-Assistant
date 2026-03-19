                           Hellobooks AI Assistant 📚🏦
Hellobooks is a specialized Retrieval-Augmented Generation (RAG) system designed to provide precise, context-aware answers to accounting queries. By bridging a curated accounting knowledge base with a Large Language Model (LLM), it ensures that financial explanations are grounded in factual data rather than general AI intuition.

🛠 Features
Accounting-Specific RAG: Uses a dedicated knowledge base of financial principles and standards.

Semantic Search: Implements embedding-based retrieval to understand the intent behind accounting questions.

Vector Infrastructure: Powered by ChromaDB for high-performance document indexing and similarity search.

Modern API: Built with FastAPI for high performance and automatic OpenAPI documentation.

Containerized: Fully Dockerized for seamless deployment across any environment.

🏗 System Architecture
The assistant follows a standard RAG pipeline to ensure accuracy:

Ingestion: Accounting documents are chunked and converted into vector embeddings.

Retrieval: When a user asks a question, the system searches ChromaDB for the most relevant context.

Augmentation: The context is fed into the LLM along with the original query.

Generation: The LLM produces a grounded, professional accounting response.Description
This project implements a Retrieval-Augmented Generation (RAG) system
that answers accounting-related questions using a small knowledge base.
Features
- Accounting knowledge base
- Embedding search
- Vector database (Chroma)
- LLM powered answers
- FastAPI backend
- Docker deployment

Setup
pip install -r requirements.txt
uvicorn app.main:app --reload
Example Request
POST /ask
{
 "question": "What is cash flow?"
}