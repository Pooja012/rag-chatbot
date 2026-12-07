import os
from dotenv import load_dotenv

load_dotenv()

LLM_API_KEY = os.getenv("LLM_API_KEY")
LLM_BASE_URL = os.getenv("LLM_BASE_URL") 
LLM_MODEL = os.getenv("LLM_MODEL") 


DATA_DIR = "data"
CHROMA_DIR = "chroma_db"
COLLECTION_NAME = "docs"

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
EMBED_MODEL = EMBEDDING_MODEL
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150
TOP_K = 5

if __name__ == "__main__":
    print("Model:", LLM_MODEL)
    print("Embedding Model:", EMBEDDING_MODEL)