"""
==========================================================
KnowledgeHub AI
Metadata Generator
==========================================================

Responsible for:

- Generating metadata for document chunks
- Enriching chunks with document information

Author  : Venkat Sai Tagore
Version : 1.0.0
"""

from typing import Dict, List


class MetadataGenerator:
    """
    Generates metadata for every chunk.
    """

    # -----------------------------------------------------
    # Generate Metadata
    # -----------------------------------------------------

    def generate(
        self,
        document_info: Dict,
        chunks: List[Dict]
    ) -> List[Dict]:
        """
        Attach metadata to every chunk.

        Args:
            document_info: Information about the document.
            chunks: Generated text chunks.

        Returns:
            List of enriched chunks.
        """

        total_chunks = len(chunks)

        enriched_chunks = []

        for chunk in chunks:

            enriched_chunks.append(
                {
                    "document_id": document_info["document_id"],
                    "document_name": document_info["original_filename"],
                    "document_path": str(document_info["saved_path"]),

                    "page_number": chunk["page_number"],
                    "chunk_number": chunk["chunk_number"],
                    "global_chunk_id": chunk["global_chunk_id"],

                    "total_pages": document_info["total_pages"],
                    "total_chunks": total_chunks,

                    "text": chunk["text"]
                }
            )

        return enriched_chunks