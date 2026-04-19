"""Property-based tests for the StoryGenerator.

Uses Hypothesis to verify correctness properties of the story generator facade.
"""

import pytest
from hypothesis import given, settings, strategies as st

from element_pool import ElementPool
from story_generator import StoryGenerator
from template_engine import TemplateEngine


class TestWhitespaceOnlyTopicsRejected:
    """Property 2: Whitespace-only topics are rejected.

    For any string composed entirely of whitespace characters (including the
    empty string), the StoryGenerator SHALL raise a ValueError and not produce
    a story.

    **Validates: Requirements 1.2**
    """

    def setup_method(self):
        pool = ElementPool()
        engine = TemplateEngine(pool)
        self.generator = StoryGenerator(engine)

    @settings(max_examples=100)
    @given(
        topic=st.text(
            alphabet=st.characters(whitelist_categories=("Zs",)),
            min_size=0,
        )
    )
    def test_whitespace_only_topics_rejected(self, topic):
        """For any whitespace-only string, StoryGenerator.generate raises
        ValueError."""
        with pytest.raises(ValueError):
            self.generator.generate(topic)

    def test_empty_string_rejected(self):
        """The empty string is also rejected as a topic."""
        with pytest.raises(ValueError):
            self.generator.generate("")


import random


class TestWhitespaceStrippingTransparent:
    """Property 3: Leading/trailing whitespace stripping is transparent.

    For any valid (non-whitespace-only) topic string padded with arbitrary
    leading and trailing whitespace, the StoryGenerator SHALL produce the same
    story as if the topic were provided already stripped (given the same random
    seed).

    **Validates: Requirements 1.3**
    """

    def setup_method(self):
        pool = ElementPool()
        engine = TemplateEngine(pool)
        self.generator = StoryGenerator(engine)

    @settings(max_examples=100)
    @given(
        topic=st.text(min_size=1).filter(lambda s: len(s.strip()) > 0),
        leading=st.text(
            alphabet=st.characters(whitelist_categories=("Zs",)),
            min_size=0,
            max_size=20,
        ),
        trailing=st.text(
            alphabet=st.characters(whitelist_categories=("Zs",)),
            min_size=0,
            max_size=20,
        ),
        seed=st.integers(min_value=0, max_value=2**32 - 1),
    )
    def test_whitespace_stripping_transparent(self, topic, leading, trailing, seed):
        """Padded topic produces the same story as the stripped topic."""
        stripped = topic.strip()
        padded = leading + topic + trailing

        random.seed(seed)
        story_from_padded = self.generator.generate(padded)

        random.seed(seed)
        story_from_stripped = self.generator.generate(stripped)

        assert story_from_padded == story_from_stripped
