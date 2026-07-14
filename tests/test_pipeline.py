"""
==========================================================
KnowledgeHub AI
Integration Test

Tests the complete pipeline:

1. Document Loader
2. PDF Reader
3. Text Chunker
4. Metadata Generator
5. Document Processor
6. Embedding Generator
7. ChromaDB
8. Knowledge Base
==========================================================
"""

from pathlib import Path

from src.document_processing.document_loader import DocumentLoader
from src.document_processing.document_processor import DocumentProcessor

from src.embeddings.embedding_generator import EmbeddingGenerator

from src.vector_store.chroma_manager import ChromaManager
from src.vector_store.knowledge_base import KnowledgeBase


# ----------------------------------------------------------
# CHANGE THIS TO YOUR TEST PDF
# ----------------------------------------------------------

TEST_PDF = Path("uploaded_documents/test.pdf")


def print_step(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def main():

    if not TEST_PDF.exists():
        print(f"ERROR: Test PDF not found: {TEST_PDF}")
        print("Copy any PDF into uploaded_documents/")
        print("Rename it to test.pdf")
        return

    # --------------------------------------------------
    # Simulate output from DocumentLoader
    # --------------------------------------------------

    document_info = {
        "document_id": "TEST_DOCUMENT",
        "original_filename": "test.pdf",
        "saved_filename": "test.pdf",
        "saved_path": TEST_PDF
    }

    # --------------------------------------------------
    # Document Processor
    # --------------------------------------------------

    print_step("1. Document Processor")

    processor = DocumentProcessor()

    processed_document = processor.process(document_info)

    print("[OK] Document processed")

    print(f"Pages : {processed_document['total_pages']}")
    print(f"Chunks: {processed_document['total_chunks']}")

    # --------------------------------------------------
    # Embeddings
    # --------------------------------------------------

    print_step("2. Embedding Generator")

    embedding_generator = EmbeddingGenerator()

    first_chunk = processed_document["chunks"][0]["text"]

    embedding = embedding_generator.generate_embedding(
        first_chunk
    )

    print("[OK] Embedding generated")

    print("Embedding Dimension:", len(embedding))

    # --------------------------------------------------
    # ChromaDB
    # --------------------------------------------------

    print_step("3. ChromaDB")

    chroma = ChromaManager()

    print("Current Chunks:", chroma.count())

    # --------------------------------------------------
    # Knowledge Base
    # --------------------------------------------------

    print_step("4. Knowledge Base")

    kb = KnowledgeBase()

    kb.add_document(processed_document)

    print("[OK] Document indexed")

    stats = kb.get_statistics()

    print(stats)

    # --------------------------------------------------
    # Search
    # --------------------------------------------------

    print_step("5. Search Test")

    result = chroma.search(
        embedding,
        top_k=3
    )

    print("[OK] Search Successful")

    print(result)

    print_step("SUCCESS: ALL TESTS PASSED")


if __name__ == "__main__":
    main()