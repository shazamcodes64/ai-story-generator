"""Template engine module for the AI Story Generator.

Selects a random story template, fills placeholders with random elements
from the ElementPool and the user-provided topic, and returns a short story.
"""

import random

from element_pool import ElementPool

TEMPLATES = [
    "Once upon a time, {character} found themselves {setting}. "
    "The topic of {topic} was on everyone's mind. "
    "{character} {event} while searching for {object}. "
    "It was a day no one would forget.",

    "{setting}, {character} stumbled upon {object}. "
    "This discovery was deeply connected to {topic}. "
    "Soon, {character} {event}. "
    "The adventure had only just begun.",

    "The story of {topic} begins {setting}. "
    "{character} had always dreamed of something more. "
    "One day, {character} {event} and found {object}. "
    "Nothing would ever be the same again.",
]


class TemplateEngine:
    """Selects a template, fills placeholders with random elements and topic."""

    def __init__(
        self,
        element_pool: ElementPool,
        templates: list[str] | None = None,
    ):
        self.element_pool = element_pool
        self.templates = templates if templates is not None else list(TEMPLATES)

    def generate(self, topic: str) -> str:
        """Select a random template, fill placeholders, and return a story.

        Uses manual string replacement instead of str.format() so that
        curly braces in user-provided topics don't cause KeyError/ValueError.

        Args:
            topic: The user-provided story topic.

        Returns:
            A story string of 3-8 sentences.
        """
        template = random.choice(self.templates)

        # Use a sentinel to protect the topic text from being altered by
        # subsequent placeholder replacements (e.g. topic = "{character}").
        sentinel = "\x00TOPIC\x00"
        story = template.replace("{topic}", sentinel)
        story = story.replace("{character}", self.element_pool.get_random("characters"))
        story = story.replace("{setting}", self.element_pool.get_random("settings"))
        story = story.replace("{event}", self.element_pool.get_random("events"))
        story = story.replace("{object}", self.element_pool.get_random("objects"))
        story = story.replace(sentinel, topic)

        return story
