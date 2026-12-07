import os
import chromadb
from openai import OpenAI
from sentence_transformers import SentenceTransformer
import config

_embedder = None
_collection = None
_llm = OpenAI(api_key=config.LLM_API_KEY, base_url=config.LLM_BASE_URL)

SYSTEM_PROMPT = (
    "you are document assistant. Answer using ONLY the context provided."
    "Give short, clear answer. if the context contains code examples, include"
    " them in code block. If the amswer is not in the context, reply exactly"
    "I don't know based on the documents."
    "Never use outside Knowledge and never guess."
)

def _get_embedder():
    global _embedder
    if _embedder is None:
        _embedder = SentenceTransformer(config.EMBEDDING_MODEL)
    return _embedder

def _get_collection():
    global _collection
    if _collection is None:
        if not os.path.exists(config.CHROMA_DIR):
            raise RuntimeError("Vector DB not found. Run python ingest.py first.")
        _collection = chromadb.PersistentClient(path=config.CHROMA_DIR).get_collection(config.COLLECTION_NAME)
    return _collection
    
def retrieve(question):
    q_emb = _get_embedder().encode([question]).tolist()
    results = _get_collection().query(
        query_embeddings=q_emb, n_results=config.TOP_K)
    return list(zip(results['documents'][0], results['metadatas'][0]))

def answer(question):
    hits = retrieve(question)
    context = "\n\n".join(doc for doc, _ in hits)
    sources = sorted({meta['source'] for _, meta in hits})
    
    response = _llm.chat.completions.create(
        model=config.LLM_MODEL,
        temperature=0,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"},
        ],
    )
    return response.choices[0].message.content, sources