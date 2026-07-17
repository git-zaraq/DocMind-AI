import chromadb

client = chromadb.PersistentClient(path="app/vector_db")

collection = client.get_or_create_collection(
    name="documents"
)


class VectorService:

    @staticmethod
    def store(chunks, embeddings):

        ids = [str(i) for i in range(len(chunks))]

        collection.add(
            ids=ids,
            documents=chunks,
            embeddings=embeddings
        )