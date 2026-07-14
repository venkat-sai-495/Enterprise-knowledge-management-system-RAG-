"""
==========================================================
KnowledgeHub AI
Document Loader
==========================================================

Responsible for:

- Validating uploaded documents
- Generating document IDs
- Saving uploaded documents
- Returning saved document information

This module contains NO UI code.

Author  : Venkat Sai Tagore
Version : 1.0.0
"""

from pathlib import Path
from uuid import uuid4
from typing import Dict
import shutil

from config import UPLOAD_FOLDER


class DocumentLoader:
    """
    Handles document validation and storage.
    """

    SUPPORTED_EXTENSIONS = {".pdf"}

    def __init__(self):

        self.upload_folder = Path(UPLOAD_FOLDER)
        self.upload_folder.mkdir(parents=True, exist_ok=True)

    # -----------------------------------------------------
    # Validate Uploaded File
    # -----------------------------------------------------

    def validate_file(self, uploaded_file) -> None:

        extension = Path(uploaded_file.name).suffix.lower()

        if extension not in self.SUPPORTED_EXTENSIONS:
            raise ValueError(
                f"Unsupported file type: {extension}"
            )

    # -----------------------------------------------------
    # Save Uploaded File
    # -----------------------------------------------------

    def save(self, uploaded_file) -> Dict:

        self.validate_file(uploaded_file)

        document_id = str(uuid4())

        extension = Path(uploaded_file.name).suffix.lower()

        saved_filename = f"{document_id}{extension}"

        saved_path = self.upload_folder / saved_filename

        with open(saved_path, "wb") as destination:
            shutil.copyfileobj(uploaded_file, destination)

        return {
            "document_id": document_id,
            "original_filename": uploaded_file.name,
            "saved_filename": saved_filename,
            "saved_path": saved_path,
        }