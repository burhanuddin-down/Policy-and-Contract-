import faiss
import numpy as np

class LocalVectorStore:
    def __init__(self):
        self.index = None
        self.chunks = []

    def add(self, chunks, vectors):
        vectors = np.asarray(vectors, dtype="float32")
        if self.index is None:
            self.index = faiss.IndexFlatIP(vectors.shape[1])
        self.index.add(vectors)
        self.chunks.extend(chunks)

    def search(self, query_vector, top_k=5):
        if self.index is None or not self.chunks:
            return []
        query = np.asarray(query_vector, dtype="float32").reshape(1, -1)
        scores, indices = self.index.search(query, min(top_k, len(self.chunks)))
        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx >= 0:
                item = dict(self.chunks[int(idx)])
                item["score"] = float(score)
                results.append(item)
        return results

    def __len__(self):
        return len(self.chunks)
