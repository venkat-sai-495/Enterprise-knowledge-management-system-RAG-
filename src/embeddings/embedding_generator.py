"""
==========================================================
KnowledgeHub AI
Embedding Generator
==========================================================

Responsible for:

- Loading the embedding model only once
- Generating vector embeddings
- Providing reusable embedding services

Author  : Venkat Sai Tagore
Version : 1.0.0
"""

from typing import List

from sentence_transformers import SentenceTransformer

from config import EMBEDDING_MODEL


class EmbeddingGenerator:
    """
    Singleton embedding generator.

    The embedding model is loaded only once
    during the application's lifetime.
    """

    _model = None

    def __init__(self):

        if EmbeddingGenerator._model is None:
            EmbeddingGenerator._model = SentenceTransformer(
                EMBEDDING_MODEL
            )

    # -----------------------------------------------------
    # Generate Single Embedding
    # -----------------------------------------------------

    def generate_embedding(
        self,
        text: str
    ) -> List[float]:

        embedding = EmbeddingGenerator._model.encode(
            text,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        return embedding.tolist()

    # -----------------------------------------------------
    # Generate Multiple Embeddings
    # -----------------------------------------------------

    def generate_embeddings(
        self,
        texts: List[str]
    ) -> List[List[float]]:

        embeddings = EmbeddingGenerator._model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        return embeddings.tolist()