"""
==========================================================
KnowledgeHub AI
Text Chunker
==========================================================

Responsible for:

- Splitting page text into chunks
- Preserving page information
- Assigning chunk numbers
- Assigning global chunk IDs

Author  : Venkat Sai Tagore
Version : 1.0.0
"""

from typing import Dict, List

from langchain_text_splitters import RecursiveCharacterTextSplitter

from config import CHUNK_SIZE, CHUNK_OVERLAP


class TextChunker:
    """
    Splits extracted page text into
    recursive chunks.
    """

    def __init__(self):

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP,
            length_function=len,
            separators=[
                "\n\n",
                "\n",
                ". ",
                " ",
                ""
            ]
        )

    # -----------------------------------------------------
    # Chunk Document
    # -----------------------------------------------------

    def chunk(self, pages: List[Dict]) -> List[Dict]:
        """
        Convert extracted pages into chunks.
        """

        chunks = []

        global_chunk_id = 1

        for page in pages:

            page_chunks = self.splitter.split_text(
                page["text"]
            )

            for chunk_number, chunk_text in enumerate(
                page_chunks,
                start=1
            ):

                chunks.append(
                    {
                        "global_chunk_id": global_chunk_id,
                        "page_number": page["page_number"],
                        "chunk_number": chunk_number,
                        "text": chunk_text
                    }
                )

                global_chunk_id += 1

        return chunks