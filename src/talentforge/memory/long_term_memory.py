import chromadb
from talentforge.core.config import settings
from sentence_transformers import SentenceTransformer

COLLECTION_NAME = "talentforge"

_embedding_model = SentenceTransformer(settings.CHROMA_EMBEDDING_MODEL)


class LongTermMemory:

    def __init__(self):

        self.client = chromadb.PersistentClient(path=settings.CHROMA_DB_DIR)
        self.collection = self.client.get_or_create_collection(COLLECTION_NAME)
        self.embedding_model = _embedding_model

    def add_document(self, doc_id: str, text: str, metadata=None):

        embedding = self.embedding_model.encode(text).tolist()

        self.collection.add(
            ids=[doc_id],
            documents=[text],
            embeddings=[embedding],
            metadatas=[metadata or {}],
        )

    def search(self, query: str, document_type: str | None = None, limit: int = 3):

        embedding = self.embedding_model.encode(query).tolist()

        kwargs = {"query_embeddings": [embedding], "n_results": limit}

        if document_type:
            kwargs["where"] = {"type": document_type}

        result = self.collection.query(**kwargs)

        return result["documents"][0]
    
    def list_policies(self):

        return self.collection.get(
            where={"type": "policy"}
        )

    def delete_policy(self, filename: str):

        result = self.collection.get(
            where={"file": filename}
        )

        ids = result["ids"]

        if ids:
            self.collection.delete(ids=ids)

        return len(ids)
    
    def delete_all_policies(self):

        result = self.collection.get(
            where={"type": "policy"}
        )

        ids = result["ids"]

        if ids:
            self.collection.delete(ids=ids)

        return len(ids)