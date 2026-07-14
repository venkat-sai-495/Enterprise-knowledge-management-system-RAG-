"""
==========================================================
KnowledgeHub AI
RAG Pipeline
==========================================================

Responsible for orchestrating the complete
Retrieval-Augmented Generation workflow.

Pipeline

User Question
      ↓
Query Processor
      ↓
Retriever
      ↓
Context Builder
      ↓
LLM Service
      ↓
Final Response

Author  : Venkat Sai Tagore
Version : 1.0.0
"""

from typing import Dict

from src.rag.query_processor import QueryProcessor
from src.rag.retriever import Retriever
from src.rag.context_builder import ContextBuilder
from src.rag.llm_service import LLMService


class RAGPipeline:
    """
    Complete Retrieval-Augmented Generation pipeline.
    """

    def __init__(self):

        self.query_processor = QueryProcessor()
        self.retriever = Retriever()
        self.context_builder = ContextBuilder()
        self.llm_service = LLMService()

    # -----------------------------------------------------
    # Ask Question
    # -----------------------------------------------------

    def ask(
        self,
        question: str
    ) -> Dict:
        """
        Execute the complete RAG pipeline.

        Args:
            question: User question

        Returns:
            Dictionary containing answer and sources.
        """

        # ---------------------------------------------
        # Process Question
        # ---------------------------------------------

        query = self.query_processor.process(question)

        # ---------------------------------------------
        # Retrieve Relevant Chunks
        # ---------------------------------------------

        retrieval_result = self.retriever.retrieve(
            query["embedding"]
        )

        # ---------------------------------------------
        # Build Context
        # ---------------------------------------------

        context = self.context_builder.build_context(
            retrieval_result
        )

        # ---------------------------------------------
        # Generate Answer
        # ---------------------------------------------

        answer = self.llm_service.generate(
            question=query["question"],
            context=context["context"]
        )

        # ---------------------------------------------
        # Final Response
        # ---------------------------------------------

        return {
            "question": query["question"],
            "answer": answer,
            "sources": context["sources"]
        }