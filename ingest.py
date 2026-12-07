import os
import re
import glob
import chromadb
from sentence_transformers import SentenceTransformer
import config

DATA_DIR = getattr(config, "DATA_DIR", "data")
CHUNK_SIZE = getattr(config, "CHUNK_SIZE", 1000)
CHUNK_OVERLAP = getattr(config, "CHUNK_OVERLAP", 150)
EXTENSIONS = (".txt", ".md", ".rst")
SKIP_DIRS = [".git", "__pycache__", "node_modules", ".gitignore"]

def find_files(root):
    for folder, dirs, files in os.walk(root):
        # Skip specified directories
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            if name.lower().endswith(EXTENSIONS):
                yield os.path.join(folder, name)
                
def split_long(text, size, overlap):
    pieces, start = [], 0
    while start < len(text):
        pieces.append(text[start:start + size])
        start += size - overlap
    return pieces

def chunk_document(text):
    """split by Markdown headings, then cut long sections into pieces."""
    # Split by Markdown headings
    sections = re.split(r"\n(?=#{1,4})", text)
    chunks = []
    for section in sections:
        section = section.strip()
        if len(section) < 40:
            continue
        heading = section.split("\n", 1)[0].lstrip("# ").strip()
        for piece in split_long(section, CHUNK_SIZE, CHUNK_OVERLAP):
            if not piece.startswith("#") and heading:
                piece = f"{heading}\n{piece}"
            chunks.append(piece)
    return chunks
              

def main():
    docs, metas, ids  = [], [], []
    files = list(find_files(DATA_DIR))
    for path in files:
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
        source = os.path.relpath(path, DATA_DIR).replace("\\", "/")
        for i, chunk in enumerate(chunk_document(text)):
            docs.append(chunk)
            metas.append({"source": source})
            ids.append(f"{source}-{i}")
            
    if not docs:
        raise SystemError("No documents found in the data directory.")
    
    print(f"Embedding {len(docs)} chunks from {len(files)} files...")
    embedding_model = SentenceTransformer(config.EMBEDDING_MODEL)
    
    db = chromadb.PersistentClient(path=config.CHROMA_DIR)
    try:
        db.delete_collection(config.COLLECTION_NAME)
    except Exception:
        pass
    collection = db.create_collection(
        config.COLLECTION_NAME
    )
    
    batch_size = 256
    for i in range(0, len(docs), batch_size):
        part = docs[i:i + batch_size]
        collection.add(
            documents=part,
            metadatas=metas[i:i + batch_size],
            ids=ids[i:i + batch_size],
            embeddings=embedding_model.encode(part).tolist()
        )
    print(f"Indexed {len(docs)} chunks from {len(files)} documents.")
    
    

if __name__ == "__main__":
    main()