"""
==========================================================
KnowledgeHub AI
Chat Service
==========================================================

Responsible for:

- Managing chat interactions
- Calling the RAG Pipeline
- Formatting responses

Author  : Venkat Sai Tagore
Version : 1.0.0
"""

from typing import Dict

from src.rag.rag_pipeline import RAGPipeline


class ChatService:
    """
    High-level chat service.
    """

    def __init__(self):

        self.pipeline = RAGPipeline()

    # -----------------------------------------------------
    # Ask Question
    # -----------------------------------------------------

    def ask(
        self,
        question: str
    ) -> Dict:
        """
        Process a user question through the
        complete RAG pipeline.
        """

        response = self.pipeline.ask(question)

        return {
            "question": response["question"],
            "answer": response["answer"],
            "sources": response["sources"]
        }