# embedder.py  ✅ FIXED

_model = None  # sirf placeholder — koi heavy import yahan nahi


def _get_model():
    """Model pehli actual call pe load hoga, phir us process me cache rahega."""
    global _model
    if _model is None:
        from sentence_transformers import SentenceTransformer  # lazy import
        _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model


def embed_texts(texts: list[str]):
    """
    Convert list of texts into embeddings
    """
    return _get_model().encode(texts, convert_to_numpy=True)