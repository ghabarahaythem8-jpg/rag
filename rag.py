import chromadb
from sentence_transformers import SentenceTransformer

DB_DIR = "chroma_db"
COLLECTION = "faq"
EMBED_MODEL = "intfloat/multilingual-e5-base"

_model = None


def get_model():
    global _model
    if _model is None:
        _model = SentenceTransformer(EMBED_MODEL)
    return _model


def embed_passages(texts):
    return get_model().encode(
        [f"passage: {t}" for t in texts],
        normalize_embeddings=True,
        show_progress_bar=True,
    ).tolist()


def embed_query(question):
    return get_model().encode([f"query: {question}"], normalize_embeddings=True)[0].tolist()


def get_collection(reset=False):
    client = chromadb.PersistentClient(path=DB_DIR)
    if reset:
        try:
            client.delete_collection(COLLECTION)
        except Exception:
            pass
    return client.get_or_create_collection(COLLECTION, metadata={"hnsw:space": "cosine"})


def add_chunks(ids, docs, metas):
    """Ajoute des chunks ; remplace d'abord les anciens chunks du même fichier."""
    col = get_collection()
    for source in {m["source"] for m in metas}:
        col.delete(where={"source": source})
    col.add(ids=ids, documents=docs, metadatas=metas, embeddings=embed_passages(docs))


def list_sources():
    """Retourne {nom_du_fichier: nombre_de_chunks}."""
    col = get_collection()
    if col.count() == 0:
        return {}
    counts = {}
    for m in col.get(include=["metadatas"])["metadatas"]:
        counts[m["source"]] = counts.get(m["source"], 0) + 1
    return counts


def retrieve(question, k=5):
    col = get_collection()
    if col.count() == 0:
        return []
    res = col.query(query_embeddings=[embed_query(question)], n_results=k)
    return [
        {"text": doc, "meta": meta, "score": 1 - dist}
        for doc, meta, dist in zip(
            res["documents"][0], res["metadatas"][0], res["distances"][0]
        )
    ]
