from modules.vector_store import search_vector
from modules.graph_store import GraphStore
from modules.ner import extract_entities

def hybrid_search(vectordb, query, alpha=0.7):
    # Vector search
    vector_results = search_vector(vectordb, query, k=5)

    # Graph search
    entities = extract_entities(query)
    graph = GraphStore()
    graph_results = []
    for ent in entities:
        graph_results.extend(graph.query_related(ent))
    graph.close()

    # Merge results
    merged = set([res.page_content for res in vector_results] + graph_results)
    return list(merged)
