"""
==========================================================
KnowledgeHub AI
RAG Pipeline Integration Test
==========================================================

Tests the complete RAG pipeline.

1. Query Processor
2. Retriever
3. Context Builder
4. LLM Service
5. RAG Pipeline
6. Chat Service
==========================================================
"""

from src.rag.query_processor import QueryProcessor
from src.rag.retriever import Retriever
from src.rag.context_builder import ContextBuilder
from src.rag.llm_service import LLMService
from src.rag.rag_pipeline import RAGPipeline
from src.rag.chat_service import ChatService


QUESTION = "What is this document about?"


def print_step(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def main():

    # --------------------------------------------------
    # Query Processor
    # --------------------------------------------------

    print_step("1. Query Processor")

    processor = QueryProcessor()

    query = processor.process(QUESTION)

    print("[OK] Query processed")

    # --------------------------------------------------
    # Retriever
    # --------------------------------------------------

    print_step("2. Retriever")

    retriever = Retriever()

    retrieval = retriever.retrieve(
        query["embedding"]
    )

    print("[OK] Retrieval successful")

    # --------------------------------------------------
    # Context Builder
    # --------------------------------------------------

    print_step("3. Context Builder")

    builder = ContextBuilder()

    context = builder.build_context(
        retrieval
    )

    print("[OK] Context built")

    # --------------------------------------------------
    # LLM Service
    # --------------------------------------------------

    print_step("4. LLM Service")

    llm = LLMService()

    answer = llm.generate(
        QUESTION,
        context["context"]
    )

    print("[OK] LLM responded")

    print("\nAnswer:\n")
    print(answer)

    # --------------------------------------------------
    # RAG Pipeline
    # --------------------------------------------------

    print_step("5. RAG Pipeline")

    pipeline = RAGPipeline()

    response = pipeline.ask(
        QUESTION
    )

    print("[OK] Pipeline successful")

    print(response)

    # --------------------------------------------------
    # Chat Service
    # --------------------------------------------------

    print_step("6. Chat Service")

    chat = ChatService()

    final_response = chat.ask(
        QUESTION
    )

    print("[OK] Chat Service successful")

    print("\nFinal Answer:\n")
    print(final_response["answer"])

    print("\nSources:")

    for source in final_response["sources"]:
        print(source)

    print("\n[SUCCESS] ALL RAG TESTS PASSED")


if __name__ == "__main__":
    main()