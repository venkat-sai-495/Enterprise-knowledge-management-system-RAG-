"""
==========================================================
KnowledgeHub AI
PDF Reader
==========================================================

Responsible for:

- Reading PDF documents
- Extracting page-wise text
- Returning document information

Author  : Venkat Sai Tagore
Version : 1.0.0
"""

from pathlib import Path
from typing import Dict, List

from pypdf import PdfReader


class PDFReader:
    """
    Reads PDF documents and extracts page-wise text.
    """

    def __init__(self, pdf_path: Path):

        self.pdf_path = Path(pdf_path)

    # -----------------------------------------------------
    # Load PDF
    # -----------------------------------------------------

    def load(self) -> PdfReader:

        if not self.pdf_path.exists():
            raise FileNotFoundError(
                f"File not found: {self.pdf_path}"
            )

        return PdfReader(str(self.pdf_path))

    # -----------------------------------------------------
    # Extract Pages
    # -----------------------------------------------------

    def extract_pages(self) -> List[Dict]:

        reader = self.load()

        pages = []

        for page_index, page in enumerate(reader.pages, start=1):

            text = page.extract_text() or ""

            pages.append(
                {
                    "page_number": page_index,
                    "text": text.strip()
                }
            )

        return pages

    # -----------------------------------------------------
    # Read Document
    # -----------------------------------------------------

    def read(self) -> Dict:
        """
        Read the complete PDF.

        Returns:
            {
                file_name,
                file_path,
                total_pages,
                pages
            }
        """

        pages = self.extract_pages()

        return {
            "file_name": self.pdf_path.name,
            "file_path": str(self.pdf_path),
            "total_pages": len(pages),
            "pages": pages
        }