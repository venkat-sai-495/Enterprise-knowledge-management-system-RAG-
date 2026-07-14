"""
==========================================================
KnowledgeHub AI
Query Processor
==========================================================

Responsible for:

- Validating user questions
- Cleaning user input
- Generating query embeddings

Author  : Venkat Sai Tagore
Version : 1.0.0
"""

from typing import Dict

from src.embeddings.embedding_generator import EmbeddingGenerator


class QueryProcessor:
    """
    Handles user query processing.
    """

    def __init__(self):

        self.embedding_generator = EmbeddingGenerator()

    # -----------------------------------------------------
    # Clean Query
    # -----------------------------------------------------

    def clean_query(
        self,
        question: str
    ) -> str:
        """
        Remove unnecessary whitespace.
        """

        return question.strip()

    # -----------------------------------------------------
    # Validate Query
    # -----------------------------------------------------

    def validate_query(
        self,
        question: str
    ) -> None:
        """
        Validate user input.
        """

        if not question.strip():
            raise ValueError(
                "Question cannot be empty."
            )

    # -----------------------------------------------------
    # Process Query
    # -----------------------------------------------------

    def process(
        self,
        question: str
    ) -> Dict:
        """
        Complete query processing.
        """

        self.validate_query(question)

        cleaned_question = self.clean_query(
            question
        )

        embedding = self.embedding_generator.generate_embedding(
            cleaned_question
        )

        return {
            "question": cleaned_question,
            "embedding": embedding
        }