from sentence_transformers import SentenceTransformer

class EmbeddingService:

    model = SentenceTransformer("all-MiniLM-L6-v2")

    @classmethod
    def generate_embeddings(cls, chunks):
        return cls.model.encode(chunks).tolist() 