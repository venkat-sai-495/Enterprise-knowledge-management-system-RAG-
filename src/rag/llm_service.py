"""
==========================================================
KnowledgeHub AI
LLM Service
==========================================================

Responsible for:

- Building the final prompt
- Sending requests to the LLM
- Returning the generated answer

Author  : Venkat Sai Tagore
Version : 1.0.0
"""

from openai import OpenAI

from config import (
    OPENROUTER_API_KEY,
    OPENROUTER_BASE_URL,
    LLM_MODEL
)

from prompts import SYSTEM_PROMPT


class LLMService:
    """
    Handles communication with the LLM.
    """

    def __init__(self):

        self.client = OpenAI(
            api_key=OPENROUTER_API_KEY,
            base_url=OPENROUTER_BASE_URL
        )

    # -----------------------------------------------------
    # Build Prompt
    # -----------------------------------------------------

    def build_prompt(
        self,
        question: str,
        context: str
    ) -> str:
        """
        Build the final prompt sent to the LLM.
        """

        return f"""
Context:

{context}

----------------------------------------

Question:

{question}

Answer using ONLY the provided context.
If the answer is not present, clearly state that the information
is not available in the uploaded documents.
"""

    # -----------------------------------------------------
    # Generate Response
    # -----------------------------------------------------

    def generate(
        self,
        question: str,
        context: str
    ) -> str:
        """
        Generate an answer from the LLM.
        """

        prompt = self.build_prompt(
            question,
            context
        )

        response = self.client.chat.completions.create(
            model=LLM_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2,
            max_tokens=512
        )

        return response.choices[0].message.content.strip()