from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
import os

def init_vector_store(persist_dir="chroma_db"):
    # Free local embeddings model
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vectordb = Chroma(
        collection_name="rag_docs",
        embedding_function=embeddings,
        persist_directory=persist_dir
    )
    return vectordb

def add_documents(vectordb, docs):
    vectordb.add_documents(docs)
    vectordb.persist()

def search_vector(vectordb, query, k=5):
    return vectordb.similarity_search(query, k=k)
