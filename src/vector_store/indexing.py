"""
==========================================================
KnowledgeHub AI
Document Indexer
==========================================================

Responsible for:

- Converting processed documents into embeddings
- Creating unique chunk IDs
- Storing everything in ChromaDB

Author  : Venkat Sai Tagore
Version : 1.0.0
"""

from src.vector_store.chroma_manager import ChromaManager
from src.embeddings.embedding_generator import EmbeddingGenerator


class DocumentIndexer:
    """
    Index processed documents into ChromaDB.
    """

    def __init__(self):

        self.embedding_generator = EmbeddingGenerator()
        self.chroma_manager = ChromaManager()

    # -----------------------------------------------------
    # Index Document
    # -----------------------------------------------------

    def index_document(
        self,
        processed_document: dict
    ) -> None:
        """
        Generate embeddings and store the
        processed document in ChromaDB.
        """

        chunks = processed_document["chunks"]

        texts = [
            chunk["text"]
            for chunk in chunks
        ]

        embeddings = self.embedding_generator.generate_embeddings(
            texts
        )

        # Create globally unique chunk IDs
        for chunk in chunks:

            chunk["chunk_id"] = (
                f"{chunk['document_id']}_"
                f"{chunk['global_chunk_id']}"
            )

        self.chroma_manager.add_documents(
            chunks=chunks,
            embeddings=embeddings
        )