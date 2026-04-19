"""Element pool module for the AI Story Generator.

Provides categorized story elements (characters, settings, events, objects)
used by the template engine to assemble stories.
"""

import random

DEFAULT_ELEMENTS = {
    "characters": [
        "a brave knight",
        "a curious scientist",
        "a lost traveler",
        "a wise owl",
        "a young wizard",
    ],
    "settings": [
        "in a dark forest",
        "on a distant planet",
        "in an ancient castle",
        "by the ocean shore",
        "in a bustling city",
    ],
    "events": [
        "discovered a hidden treasure",
        "faced a great challenge",
        "made an unexpected friend",
        "solved a mysterious puzzle",
        "embarked on a journey",
    ],
    "objects": [
        "a glowing amulet",
        "an old map",
        "a magical book",
        "a strange device",
        "a golden key",
    ],
}


class ElementPool:
    """Stores and serves categorized story elements."""

    def __init__(self):
        self.characters: list[str] = list(DEFAULT_ELEMENTS["characters"])
        self.settings: list[str] = list(DEFAULT_ELEMENTS["settings"])
        self.events: list[str] = list(DEFAULT_ELEMENTS["events"])
        self.objects: list[str] = list(DEFAULT_ELEMENTS["objects"])

    def get_random(self, category: str) -> str:
        """Return a random element from the specified category.

        Args:
            category: One of 'characters', 'settings', 'events', or 'objects'.

        Returns:
            A randomly selected element string.

        Raises:
            ValueError: If the category name is not valid.
        """
        try:
            elements = getattr(self, category)
        except AttributeError:
            raise ValueError(
                f"Invalid category '{category}'. "
                f"Valid categories: characters, settings, events, objects"
            )

        if not isinstance(elements, list):
            raise ValueError(
                f"Invalid category '{category}'. "
                f"Valid categories: characters, settings, events, objects"
            )

        return random.choice(elements)
