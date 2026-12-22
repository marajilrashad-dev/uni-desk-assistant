from pathlib import Path

BASE = Path(__file__).parent
INDEX_PATH = BASE / "vector_store" / "index.faiss"
CHUNKS_PATH = BASE / "vector_store" / "chunks.json"

EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
LLM_MODEL = "openai/gpt-oss-120b"
TOP_K = 4
MIN_SCORE = 0.3
NOT_FOUND = "I couldn't find this in the university documents"
