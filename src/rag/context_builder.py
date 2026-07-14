"""
==========================================================
KnowledgeHub AI
Context Builder
==========================================================

Responsible for:

- Building context from retrieved chunks
- Preserving source information
- Preparing the final prompt for the LLM

Author  : Venkat Sai Tagore
Version : 1.0.0
"""

from typing import Dict, List


class ContextBuilder:
    """
    Builds the context passed to the LLM.
    """

    # -----------------------------------------------------
    # Build Context
    # -----------------------------------------------------

    def build_context(
        self,
        retrieval_result: Dict
    ) -> Dict:
        """
        Build formatted context from ChromaDB search results.

        Args:
            retrieval_result: Output from Retriever.

        Returns:
            Dictionary containing formatted context and sources.
        """

        documents = retrieval_result.get("documents", [[]])[0]
        metadatas = retrieval_result.get("metadatas", [[]])[0]

        # Handle empty results
        if not documents or not metadatas:
            return {
                "context": "No relevant documents found in the knowledge base.",
                "sources": []
            }

        context_sections: List[str] = []
        sources: List[Dict] = []

        for index, (document, metadata) in enumerate(
            zip(documents, metadatas),
            start=1
        ):

            context_sections.append(
                f"[Document {index}]\n{document}"
            )

            sources.append(
                {
                    "document_name": metadata.get("document_name"),
                    "page_number": metadata.get("page_number"),
                    "chunk_number": metadata.get("chunk_number"),
                    "global_chunk_id": metadata.get("global_chunk_id")
                }
            )

        return {
            "context": "\n\n".join(context_sections),
            "sources": sources
        }