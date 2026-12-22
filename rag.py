import json
import faiss
from sentence_transformers import SentenceTransformer
import config


def load_store():
    model = SentenceTransformer(config.EMBED_MODEL)
    index = faiss.read_index(str(config.INDEX_PATH))
    with open(config.CHUNKS_PATH, encoding="utf-8") as f:
        chunks = json.load(f)
    return model, index, chunks


def search(question, model, index, chunks):
    vector = model.encode([question], normalize_embeddings=True)
    scores, ids = index.search(vector, config.TOP_K)
    return [chunks[i] for s, i in zip(scores[0], ids[0])
            if i >= 0 and s >= config.MIN_SCORE]
