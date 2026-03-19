from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from transformers import pipeline
from langchain_community.llms import HuggingFacePipeline


# Load embedding model (FREE)
def get_embedding_model():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


# Load LLM (FREE)
def get_llm():
    return pipeline(
        "text2text-generation",   # ✅ correct for FLAN
        model="google/flan-t5-base",
        # model="tiiuae/falcon-rw-1b",
        max_new_tokens=300
    )


# Main RAG function
# def get_answer(question: str):

#     # Step 1: Load embeddings
#     embeddings = get_embedding_model()

#     # Step 2: Load vector DB
#     db = Chroma(
#         persist_directory="vector_db",
#         embedding_function=embeddings
#     )

#     # Step 3: Retrieve relevant docs
#     docs = db.similarity_search(question, k=3)

#     # Step 4: Combine context
#     context = "\n\n".join([doc.page_content for doc in docs])

#     # Step 5: Load LLM
#     llm = get_llm()

#     # Step 6: Create prompt
#     prompt = f"""
# You are an accounting assistant.

# Answer the question using ONLY the context below.

# If the answer is not in the context, say "I don't know".

# Context:
# {context}

# Question:
# {question}

# Answer:
# """

#     # Step 7: Generate response
#     response = llm.invoke(prompt)

#     return response

def get_answer(question: str):

    embeddings = get_embedding_model()

    db = Chroma(
        persist_directory="vector_db",
        embedding_function=embeddings
    )

    # 🔍 DEBUG
    print("\nQUESTION:", question)

    docs = db.similarity_search(question, k=3)

    print("\nRETRIEVED DOCS:")
    for d in docs:
        print("-", d.page_content[:100])

    if not docs:
        return "No relevant information found."

    context = "\n\n".join([doc.page_content for doc in docs])

    llm = get_llm()

    prompt = f"""
Answer the question using bullet points based on the context.

Context:
{context}

Question:
{question}
"""

    result = llm(prompt)

    return result[0]["generated_text"]

# def get_answer(question: str):

#     embeddings = get_embedding_model()

#     db = Chroma(
#         persist_directory="vector_db",
#         embedding_function=embeddings
#     )

#     print("\nQUESTION:", question)

#     docs = db.similarity_search(question, k=3)

#     print("\nRETRIEVED DOCS:")
#     for d in docs:
#         print("-", d.page_content[:100])

#     if not docs:
#         return "No relevant information found."

#     context = "\n\n".join([doc.page_content for doc in docs])

#     llm = get_llm()

#     prompt = f"""
# Answer the question in one short paragraph using the context below.

# Context:
# {context}

# Question: {question}

# Answer:
# """

#     result = llm(prompt)
#     return result[0]["generated_text"]
#     # raw_output = result[0]["generated_text"].strip()

#     # if "Answer:" in raw_output:
#     #     answer = raw_output.split("Answer:")[-1].strip()
#     # else:
#     #     answer = raw_output

#     # return answer

# def get_answer(question: str):

#     embeddings = get_embedding_model()

#     db = Chroma(
#         persist_directory="vector_db",
#         embedding_function=embeddings
#     )

#     docs = db.similarity_search(question, k=2)

#     if not docs:
#         return "No relevant information found."

#     context = "\n\n".join([doc.page_content for doc in docs])

#     llm = get_llm()

#     prompt = f"""
# Answer the question based on the context.

# Context:
# {context}

# Question: {question}

# Answer:
# """

#     result = llm(prompt)

#     raw_output = result[0]["generated_text"].strip()

#     print("RAW OUTPUT:", raw_output)  # debug once

#     if "Answer:" in raw_output:
#         answer = raw_output.split("Answer:")[-1].strip()
#     else:
#         answer = raw_output

#     return answer