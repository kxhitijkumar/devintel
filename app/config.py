import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
INDEX_PATH = os.path.join(DATA_DIR, "faiss.index")
METADATA_PATH = os.path.join(DATA_DIR, "metadata.json")

EMBED_MODEL = "BAAI/bge-base-en-v1.5"
LLM_MODEL = "qwen2.5-coder:3b"

# Ensure data dir exists
os.makedirs(DATA_DIR, exist_ok=True)