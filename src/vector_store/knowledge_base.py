"""
==========================================================
KnowledgeHub AI
Knowledge Base
==========================================================

Responsible for:

- Managing the enterprise knowledge base
- Indexing processed documents
- Removing documents
- Retrieving statistics

Author  : Venkat Sai Tagore
Version : 1.0.0
"""
from pathlib import Path
from src.vector_store.indexing import DocumentIndexer
from src.vector_store.chroma_manager import ChromaManager


class KnowledgeBase:
    """
    High-level interface for interacting
    with the enterprise knowledge base.
    """

    def __init__(self):

        self.indexer = DocumentIndexer()
        self.chroma = ChromaManager()

    # -----------------------------------------------------
    # Add Document
    # -----------------------------------------------------

    def add_document(
        self,
        processed_document: dict
    ) -> None:
        """
        Index a processed document.
        """

        self.indexer.index_document(
            processed_document
        )

    # -----------------------------------------------------
    # Delete Document
    # -----------------------------------------------------

    def delete_document(
        self,
        document_id: str,
        document_path: str
    ) -> None:
        """
        Delete a document from the knowledge base
        and remove the uploaded file.
        """

    # -----------------------------------------
    # Delete vectors from ChromaDB
    # -----------------------------------------

        self.chroma.delete_document(
            document_id
        )

    # -----------------------------------------
    # Delete uploaded file
    # -----------------------------------------

        try:

            file_path = Path(document_path)

            if file_path.exists():

                file_path.unlink()

        except Exception:

            pass
    # -----------------------------------------------------
    # Knowledge Base Statistics
    # -----------------------------------------------------

    def get_statistics(self) -> dict:
        """
        Return knowledge base statistics.
        """

        return {
            "total_chunks": self.chroma.count()
        }

# -----------------------------------------------------
    # Reset Knowledge Base
    # -----------------------------------------------------
    def list_documents(self):
        """
        Return all indexed documents.
        """

        try:

            collection = self.chroma.collection.get()
            
            metadatas = collection.get("metadatas", [])

            if not metadatas:
                return []

            documents = {}

            for metadata in metadatas:

                document_name = metadata.get(
                    "document_name",
                    "Unknown"
                )

                if document_name not in documents:

                    documents[document_name] = {
                        "document_id": metadata.get(
                            "document_id",
                            ""
                        ),
                        "document_name": document_name,
                        "document_path": metadata.get(
                            "document_path",
                            ""
                        ),
                        "pages": set(),
                        "chunks": 0
                    }

                page = metadata.get(
                    "page_number",
                    0
                )

                documents[document_name]["pages"].add(
                    page
                )

                documents[document_name]["chunks"] += 1

            results = []

            for document in documents.values():

                results.append(
                    {
                        "document_id": document["document_id"],
                        "document_name": document["document_name"],
                        "document_path": document["document_path"],
                        "total_pages": len(document["pages"]),
                        "total_chunks": document["chunks"]
                    }
                )

            return results

        except Exception:

            return []
        

   # def reset(self) -> None:
    #    """
     #   Delete all indexed documents.
      #  """
#
 #       self.chroma.reset()