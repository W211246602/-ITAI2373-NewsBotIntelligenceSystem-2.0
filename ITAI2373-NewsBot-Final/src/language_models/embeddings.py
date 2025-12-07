try:
    from sentence_transformers import SentenceTransformer
    _model = SentenceTransformer('all-MiniLM-L6-v2')
except Exception:
    _model = None
import numpy as np
class Embeddings:
    def encode(self, texts):
        if _model:
            return _model.encode(texts, show_progress_bar=False)
        return np.random.rand(len(texts),384)
