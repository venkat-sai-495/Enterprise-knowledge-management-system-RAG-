"""
==========================================================
KnowledgeHub AI
Document Processor
==========================================================

Responsible for orchestrating the complete
document processing pipeline.

Pipeline

Upload
    ↓
PDF Reader
    ↓
Text Chunker
    ↓
Metadata Generator
    ↓
Processed Document

Author  : Venkat Sai Tagore
Version : 1.1.0
"""

from importlib import metadata
from typing import Dict

from src.document_processing.pdf_reader import PDFReader
from src.document_processing.text_chunker import TextChunker
from src.document_processing.metadata_generator import MetadataGenerator
print(">>> USING DocumentProcessor from src/document_processing/document_processor.py")

class DocumentProcessor:
    """
    Complete document processing pipeline.
    """

    def __init__(self):

        self.chunker = TextChunker()
        self.metadata_generator = MetadataGenerator()

    # -----------------------------------------------------
    # Process Document
    # -----------------------------------------------------

    def process(
        self,
        document_info: Dict
    ) -> Dict:
        """
        Process a saved PDF document.

        Args:
            document_info:
                Output from DocumentLoader.save()

        Returns:
            Fully processed document.
        """

        # ------------------------------------------
        # Read PDF
        # ------------------------------------------

        pdf_reader = PDFReader(
            document_info["saved_path"]
        )

        pdf = pdf_reader.read()

        pages = pdf["pages"]

        # ------------------------------------------
        # Chunk Document
        # ------------------------------------------

        chunks = self.chunker.chunk(
            pages
        )

        # ------------------------------------------
        # Validate Extracted Text
        # ------------------------------------------

        if not chunks:

            raise ValueError(
                "No selectable text was found in this PDF.\n\n"
                "This document appears to be a scanned or image-based PDF.\n\n"
                "Current Version Supports:\n"
                "• Text-based PDFs\n\n"
                "Not Yet Supported:\n"
                "• Scanned PDFs\n"
                "• Image-only PDFs\n"
                "• Camera-scanned documents\n\n"
                "OCR support will be added in the Enterprise version."
            )

        # ------------------------------------------
        # Add Page Count
        # ------------------------------------------

        document_info["total_pages"] = pdf["total_pages"]

        # ------------------------------------------
        # Generate Metadata
        # ------------------------------------------

        metadata = self.metadata_generator.generate(
            document_info=document_info,
            chunks=chunks
        )

        print("\n===== FIRST METADATA =====")

        if metadata:
            print(metadata[0])

        print("==========================\n")


        # ------------------------------------------
        # Return Processed Document
        # ------------------------------------------

        return {
            "document_id": document_info["document_id"],
            "document_name": document_info["original_filename"],
            "document_path": str(document_info["saved_path"]),
            "total_pages": pdf["total_pages"],
            "total_chunks": len(metadata),
            "chunks": metadata
        }