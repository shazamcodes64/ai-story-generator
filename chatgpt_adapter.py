"""AI adapter for the AI Story Generator.

Manages OpenRouter API calls, timeout handling, and error recovery.
Returns None on any failure to trigger fallback to template-based generation.
"""

from __future__ import annotations

import logging
import os

from openai import OpenAI

logger = logging.getLogger(__name__)


class ChatGPTAdapter:
    """Adapter that interfaces with OpenRouter API to generate stories."""

    TIMEOUT = 30  # seconds

    def __init__(self, api_key: str | None = None):
        """Initialize the adapter with an API key.

        Args:
            api_key: OpenRouter API key. If not provided, reads from the
                     OPENROUTER_API_KEY environment variable.

        Raises:
            ValueError: If no API key is provided and OPENROUTER_API_KEY is not set.
        """
        resolved_key = api_key or os.environ.get("OPENROUTER_API_KEY")
        if not resolved_key:
            raise ValueError(
                "OpenRouter API key is required. Provide it as a parameter or set "
                "the OPENROUTER_API_KEY environment variable."
            )
        self._client = OpenAI(
            api_key=resolved_key,
            base_url="https://openrouter.ai/api/v1",
            timeout=self.TIMEOUT,
        )

    def generate(self, topic: str, sentences: int = 5, tone: str = "neutral") -> str | None:
        """Generate a short story about the given topic using OpenRouter.

        Returns None on any failure so the caller can fall back to template mode.
        """
        tone_instruction = f" The tone should be {tone}." if tone != "neutral" else ""
        try:
            response = self._client.chat.completions.create(
                model="openrouter/auto",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            f"You are a creative story writer. Write a story "
                            f"of exactly {sentences} sentences based on the topic provided by "
                            f"the user.{tone_instruction} Only output the story text, nothing else."
                        ),
                    },
                    {"role": "user", "content": topic},
                ],
            )

            story = response.choices[0].message.content
            if not story or not story.strip():
                logger.warning(
                    "OpenRouter returned an empty response for topic '%s'.", topic
                )
                return None
            return story.strip()

        except Exception as exc:
            logger.warning(
                "OpenRouter API call failed for topic '%s': %s", topic, exc
            )
            return None
