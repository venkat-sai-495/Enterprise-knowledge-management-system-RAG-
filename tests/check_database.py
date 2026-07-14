"""
==========================================================
KnowledgeHub AI
Database Diagnostic Test
==========================================================

Checks whether uploaded documents are actually stored
inside ChromaDB.

Author  : Venkat Sai Tagore
Version : 1.0.0
"""

from src.vector_store.chroma_manager import ChromaManager


def main():

    print("\n" + "=" * 60)
    print("KnowledgeHub AI - Database Diagnostic")
    print("=" * 60)

    chroma = ChromaManager()

    collection = chroma.collection

    total_chunks = collection.count()

    print(f"\nTotal Chunks : {total_chunks}")

    if total_chunks == 0:
        print("\n❌ Database is EMPTY!")
        print("No documents have been indexed.")
        return

    data = collection.get()

    ids = data.get("ids", [])
    metadatas = data.get("metadatas", [])

    print(f"Stored Chunk IDs : {len(ids)}")

    documents = {}

    for metadata in metadatas:

        document_name = metadata.get(
            "document_name",
            "Unknown"
        )

        if document_name not in documents:
            documents[document_name] = 0

        documents[document_name] += 1

    print("\nIndexed Documents")
    print("-" * 60)

    for name, chunks in documents.items():
        print(f"{name}  -->  {chunks} chunks")

    print("\n✅ Database check completed successfully.")


if __name__ == "__main__":
    main()