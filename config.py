"""
==========================================================
KnowledgeHub AI
Configuration Module
==========================================================

This module loads and validates all application
configuration from environment variables.

Author  : Venkat Sai Tagore
Version : 1.0.0
"""

from pathlib import Path

from dotenv import load_dotenv
import os

# ---------------------------------------------------------
# Load Environment Variables
# ---------------------------------------------------------

load_dotenv()

# ---------------------------------------------------------
# Application Information
# ---------------------------------------------------------

APP_NAME = os.getenv("APP_NAME", "KnowledgeHub AI")
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")

# ---------------------------------------------------------
# Project Directories
# ---------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

# Resolve paths as absolute paths to ensure persistence across sessions
UPLOAD_FOLDER = Path(
    os.getenv(
        "UPLOAD_FOLDER",
        BASE_DIR / "uploaded_documents"
    )
).resolve()

CHROMA_DB_PATH = Path(
    os.getenv(
        "CHROMA_DB_PATH",
        BASE_DIR / "chroma_db"
    )
).resolve()

# Create directories if they don't exist
UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)
CHROMA_DB_PATH.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------
# OpenRouter Configuration
# ---------------------------------------------------------

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

# Working models (your API key has credits)
# Note: Free models on OpenRouter are often rate-limited or unavailable
LLM_MODEL = os.getenv(
    "LLM_MODEL",
    "meta-llama/llama-3-8b-instruct"
)
# Other models you can try (need credits):
# "meta-llama/llama-3.1-8b-instruct"
# "mistralai/mistral-7b-instruct"
# "google/gemma-2-9b-it"
# "qwen/qwen-2.5-7b-instruct"
# "microsoft/phi-3-mini-128k-instruct"

# ---------------------------------------------------------
# Embedding Configuration
# ---------------------------------------------------------

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "sentence-transformers/all-MiniLM-L6-v2"
)

# ---------------------------------------------------------
# ChromaDB Configuration
# ---------------------------------------------------------

COLLECTION_NAME = os.getenv(
    "COLLECTION_NAME",
    "company_knowledge"
)

# ---------------------------------------------------------
# Chunking Configuration
# ---------------------------------------------------------

CHUNK_SIZE = int(
    os.getenv("CHUNK_SIZE", 1000)
)

CHUNK_OVERLAP = int(
    os.getenv("CHUNK_OVERLAP", 200)
)

TOP_K_RESULTS = int(
    os.getenv("TOP_K_RESULTS", 5)
)

# ---------------------------------------------------------
# Streamlit Configuration
# ---------------------------------------------------------

STREAMLIT_SERVER_PORT = int(
    os.getenv("STREAMLIT_SERVER_PORT", 8501)
)

# ---------------------------------------------------------
# Configuration Validation
# ---------------------------------------------------------

def validate_config() -> None:
    """
    Validate required configuration before
    starting the application.
    """

    if not OPENROUTER_API_KEY:
        raise ValueError(
            "OPENROUTER_API_KEY is missing.\n"
            "Please create a .env file and add your API key."
        )

    if CHUNK_SIZE <= 0:
        raise ValueError("CHUNK_SIZE must be greater than 0.")

    if CHUNK_OVERLAP < 0:
        raise ValueError("CHUNK_OVERLAP cannot be negative.")

    if CHUNK_OVERLAP >= CHUNK_SIZE:
        raise ValueError(
            "CHUNK_OVERLAP must be smaller than CHUNK_SIZE."
        )

    if TOP_K_RESULTS <= 0:
        raise ValueError(
            "TOP_K_RESULTS must be greater than 0."
        )

# ---------------------------------------------------------
# Run Validation
# ---------------------------------------------------------


OPENROUTER_BASE_URL = os.getenv(
    "OPENROUTER_BASE_URL",
    "https://openrouter.ai/api/v1"
)