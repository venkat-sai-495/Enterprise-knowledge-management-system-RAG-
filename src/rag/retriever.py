"""
==========================================================
KnowledgeHub AI
Retriever
==========================================================

Responsible for:

- Searching ChromaDB
- Retrieving relevant chunks
- Returning semantic search results

Author  : Venkat Sai Tagore
Version : 1.0.0
"""

from typing import Dict

from config import TOP_K_RESULTS
from src.vector_store.chroma_manager import ChromaManager


class Retriever:
    """
    Retrieves relevant document chunks
    using semantic search.
    """

    def __init__(self):

        self.chroma_manager = ChromaManager()

    # -----------------------------------------------------
    # Retrieve Relevant Chunks
    # -----------------------------------------------------

    def retrieve(
        self,
        embedding: list,
        top_k: int = TOP_K_RESULTS
    ) -> Dict:
        """
        Retrieve the Top-K most relevant chunks.

        Args:
            embedding: Query embedding.
            top_k: Number of chunks to retrieve.

        Returns:
            ChromaDB search result.
        """

        results = self.chroma_manager.search(
            embedding=embedding,
            top_k=top_k
        )

        return results