import faiss
import json
import numpy as np
from sentence_transformers import SentenceTransformer
from app.config import INDEX_PATH, METADATA_PATH, EMBED_MODEL
from app.graph import build_call_graph

def get_context(query: str, top_k=3):
    model = SentenceTransformer(EMBED_MODEL)
    index = faiss.read_index(INDEX_PATH)
    with open(METADATA_PATH, "r") as f:
        symbols = json.load(f)
    
    # Vector Search
    query_vector = model.encode([query])
    distances, indices = index.search(np.array(query_vector).astype('float32'), top_k)
    
    results = [symbols[i] for i in indices[0] if i != -1]
    
    # Graph Expansion (Add Callees)
    G = build_call_graph(symbols)
    expanded_context = list(results)
    
    for r in results:
        if r['name'] in G:
            callees = list(G.successors(r['name']))
            for c_name in callees[:2]: # Limit expansion
                # Find the actual symbol data for the callee
                callee_data = next((s for s in symbols if s['name'] == c_name), None)
                if callee_data: expanded_context.append(callee_data)
                
    return expanded_context