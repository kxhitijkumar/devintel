import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from app.config import INDEX_PATH, METADATA_PATH, EMBED_MODEL

def create_index(symbols: list):
    model = SentenceTransformer(EMBED_MODEL)
    
    # Format: Function Name + Docstring + File Path
    texts = [f"Function: {s['name']}\nFile: {s['file']}\nDoc: {s['docstring']}" for s in symbols]
    embeddings = model.encode(texts)
    
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(np.array(embeddings).astype('float32'))
    
    faiss.write_index(index, INDEX_PATH)
    with open(METADATA_PATH, "w") as f:
        json.dump(symbols, f)