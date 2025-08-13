import streamlit as st
from modules.vector_store import init_vector_store
from modules.retrieval import hybrid_search

st.set_page_config(page_title="Hybrid RAG Demo", layout="wide")
st.title("Hybrid RAG with Graph Knowledge Integration")

vectordb = init_vector_store()

query = st.text_input("Enter your query:")

if st.button("Search") and query:
    results = hybrid_search(vectordb, query)
    for r in results:
        st.write(r)
