
from dotenv import load_dotenv
import os

from src.helper import (
    load_pdf_file,
    filter_to_minimal_docs,
    text_split,
    download_hugging_face_embeddings
)

from pinecone import Pinecone, ServerlessSpec
from langchain_pinecone import PineconeVectorStore


# ============================================================
# LOAD ENVIRONMENT VARIABLES
# ============================================================

load_dotenv()

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")

if not PINECONE_API_KEY:
    raise ValueError(
        "PINECONE_API_KEY is not set in the .env file."
    )


# ============================================================
# LOAD PDF FILES
# ============================================================

print("Loading PDF files...")

extracted_data = load_pdf_file(data="data/")

print(
    f"PDF loading completed. "
    f"Documents loaded: {len(extracted_data)}"
)


# ============================================================
# FILTER / CLEAN DOCUMENTS
# ============================================================

print("Cleaning documents...")

filtered_data = filter_to_minimal_docs(extracted_data)

print(
    f"Document cleaning completed. "
    f"Documents remaining: {len(filtered_data)}"
)


# ============================================================
# TEXT CHUNKING
# ============================================================

print("Splitting documents into chunks...")

text_chunks = text_split(filtered_data)

print(
    f"Text splitting completed. "
    f"Total chunks: {len(text_chunks)}"
)


# ============================================================
# HUGGING FACE EMBEDDINGS
# ============================================================

print("Loading Hugging Face embeddings...")

embeddings = download_hugging_face_embeddings()

print("Embeddings loaded successfully.")


# ============================================================
# CONNECT TO PINECONE
# ============================================================

print("Connecting to Pinecone...")

pc = Pinecone(
    api_key=PINECONE_API_KEY
)


# ============================================================
# PINECONE INDEX
# ============================================================

index_name = "medical-chatbot"

# 384 must match the dimension of your
# Hugging Face embedding model.

if not pc.has_index(index_name):

    print(f"Creating Pinecone index: {index_name}")

    pc.create_index(
        name=index_name,
        dimension=384,
        metric="cosine",
        spec=ServerlessSpec(
            cloud="aws",
            region="us-east-1"
        )
    )

    print("Pinecone index created successfully.")

else:

    print(
        f"Pinecone index '{index_name}' "
        "already exists."
    )


# ============================================================
# CREATE PINECONE VECTOR STORE
# ============================================================

print("Uploading document embeddings to Pinecone...")

docsearch = PineconeVectorStore.from_documents(
    documents=text_chunks,
    index_name=index_name,
    embedding=embeddings
)


# ============================================================
# COMPLETE
# ============================================================

print("\n==========================================")
print("Medical RAG database setup completed!")
print("==========================================")
print(f"Index: {index_name}")
print(f"Chunks uploaded: {len(text_chunks)}")
print("Embedding dimension: 384")
print("Vector database: Pinecone")
print("==========================================")