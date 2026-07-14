"""
==========================================================
KnowledgeHub AI
ChromaDB Manager
==========================================================

Responsible for:

- Initializing ChromaDB
- Managing collections
- Adding embeddings
- Retrieving documents
- Deleting documents

Author  : Venkat Sai Tagore
Version : 2.0.0
"""

from typing import Dict, List

import chromadb
from chromadb.config import Settings

from config import (
    CHROMA_DB_PATH,
    COLLECTION_NAME
)


class ChromaManager:
    """
    Handles all ChromaDB operations.
    """

    def __init__(self):

        self.client = chromadb.PersistentClient(
            path=str(CHROMA_DB_PATH.resolve()),
            settings=Settings(
                anonymized_telemetry=False
            )
        )

        self.collection = self.client.get_or_create_collection(
            name=COLLECTION_NAME
        )

    # --------------------------------------------------

    def add_documents(
        self,
        chunks: List[Dict],
        embeddings: List[List[float]]
    ) -> None:

        if not chunks:
            return

        ids = [
            chunk["chunk_id"]
            for chunk in chunks
        ]

        documents = [
            chunk["text"]
            for chunk in chunks
        ]

        metadatas = []

        for chunk in chunks:

            metadata = {
                key: value
                for key, value in chunk.items()
                if key != "text"
            }

            metadatas.append(metadata)

        self.collection.add(
            ids=ids,
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas
        )

    # --------------------------------------------------

    def get_first_document_name(self):

        collection = self.collection.get()

        metadatas = collection.get("metadatas", [])

        if metadatas and len(metadatas) > 0:

            return metadatas[0].get("document_name", "Unknown")

        return None

    # --------------------------------------------------

    def search(
        self,
        embedding,
        top_k
    ):

        return self.collection.query(
            query_embeddings=[embedding],
            n_results=top_k
        )

    # --------------------------------------------------

    def delete_document(
        self,
        document_id
    ):

        self.collection.delete(
            where={
                "document_id": document_id
            }
        )

    # --------------------------------------------------

    def count(self):

        return self.collection.count()

    # --------------------------------------------------

    def reset(self):

        self.client.delete_collection(
            COLLECTION_NAME
        )

        self.collection = self.client.get_or_create_collection(
            name=COLLECTION_NAME
        )