
import chromadb
import numpy as np

from vector.embeddings import LocalEmbedding


class VectorStore:
    def __init__(self, path="data/chroma", dimensions=128):
        self.embedding = LocalEmbedding()
        self.dimensions = dimensions

        self.client = chromadb.PersistentClient(path=path)

        self.collection = self.client.get_or_create_collection(
            name="memories_128d",
            metadata={"hnsw:space": "cosine"}
        )

    def process_embedding(self, vector):
        vector = np.asarray(vector, dtype=np.float32)

        if len(vector) < self.dimensions:
            raise ValueError(
                f"Embedding has {len(vector)} dimensions, "
                f"expected at least {self.dimensions}"
            )

        # Truncate to 128 dimensions
        vector = vector[:self.dimensions]

        # L2 normalization
        norm = np.linalg.norm(vector)

        if norm == 0:
            raise ValueError("Cannot normalize a zero vector")

        vector = vector / norm

        return vector.tolist()

    def add(self, memory_id: str, text: str):
        vector = self.embedding.embed_one(text)
        vector = self.process_embedding(vector)

        self.collection.upsert(
            ids=[memory_id],
            documents=[text],
            embeddings=[vector]
        )

    def search(self, query: str, limit=5):
        vector = self.embedding.embed_one(query)
        vector = self.process_embedding(vector)

        return self.collection.query(
            query_embeddings=[vector],
            n_results=min(limit, self.count())
        )

    def delete(self, memory_id: str):
        self.collection.delete(ids=[memory_id])

    def count(self):
        return self.collection.count()
