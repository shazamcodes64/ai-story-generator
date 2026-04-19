"""Story generator facade for the AI Story Generator.

Validates user-provided topics and delegates story generation to either
the template engine or the ChatGPT adapter based on the selected mode.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from chatgpt_adapter import ChatGPTAdapter

from template_engine import TemplateEngine


class StoryGenerator:
    """Core facade: validates topic, delegates to engine or adapter."""

    def __init__(
        self,
        template_engine: TemplateEngine,
        chatgpt_adapter: ChatGPTAdapter | None = None,
    ):
        self.template_engine = template_engine
        self.chatgpt_adapter = chatgpt_adapter

    def _validate_topic(self, topic: str) -> str:
        """Strip whitespace and raise ValueError if the result is empty.

        Args:
            topic: The raw user-provided topic string.

        Returns:
            The stripped topic string.

        Raises:
            ValueError: If the topic is empty or whitespace-only.
        """
        stripped = topic.strip()
        if not stripped:
            raise ValueError(
                "A valid topic is required. The topic must not be empty or whitespace-only."
            )
        return stripped

    def generate(self, topic: str, mode: str = "template", sentences: int = 5, tone: str = "neutral") -> str:
        """Validate topic and delegate to the appropriate generation engine.

        Args:
            topic: The user-provided story topic.
            mode: Generation mode — "template" or "ai".

        Returns:
            The generated story string.

        Raises:
            ValueError: If the topic is empty/whitespace-only or the mode is invalid.
        """
        validated_topic = self._validate_topic(topic)

        if mode == "template":
            return self.template_engine.generate(validated_topic)
        elif mode == "ai":
            if self.chatgpt_adapter is not None:
                result = self.chatgpt_adapter.generate(validated_topic, sentences=sentences, tone=tone)
                if result is not None:
                    return result
            # Fallback to template engine when adapter is missing or returns None
            return self.template_engine.generate(validated_topic)
        else:
            raise ValueError(
                f"Invalid mode '{mode}'. Valid modes are: 'template', 'ai'."
            )
