"""Unit tests for StoryGenerator class.

Validates: Requirements 1.1, 1.2, 1.3
"""

import pytest

from element_pool import ElementPool
from template_engine import TemplateEngine
from story_generator import StoryGenerator


class TestStoryGeneratorValidTopic:
    """Tests for valid topic acceptance and delegation to template engine."""

    def setup_method(self):
        self.pool = ElementPool()
        self.engine = TemplateEngine(self.pool)
        self.generator = StoryGenerator(self.engine)

    def test_valid_topic_returns_non_empty_story(self):
        """Requirement 1.1: non-empty topic is accepted and produces a story."""
        story = self.generator.generate("dragons")
        assert isinstance(story, str)
        assert len(story) > 0

    def test_valid_topic_story_contains_topic(self):
        """Requirement 1.1, 2.4: generated story includes the topic text."""
        topic = "Space Adventure"
        story = self.generator.generate(topic)
        assert topic in story

    def test_valid_topic_delegates_to_template_engine(self):
        """Requirement 1.1: template mode delegates to TemplateEngine."""
        story = self.generator.generate("robots", mode="template")
        assert isinstance(story, str)
        assert len(story) > 0

    def test_leading_trailing_whitespace_stripped(self):
        """Requirement 1.3: whitespace is stripped before processing."""
        story = self.generator.generate("  ocean voyage  ")
        assert "ocean voyage" in story


class TestStoryGeneratorEmptyTopic:
    """Tests for empty string topic rejection."""

    def setup_method(self):
        self.pool = ElementPool()
        self.engine = TemplateEngine(self.pool)
        self.generator = StoryGenerator(self.engine)

    def test_empty_string_raises_value_error(self):
        """Requirement 1.2: empty string raises ValueError."""
        with pytest.raises(ValueError):
            self.generator.generate("")


class TestStoryGeneratorWhitespaceTopic:
    """Tests for whitespace-only topic rejection."""

    def setup_method(self):
        self.pool = ElementPool()
        self.engine = TemplateEngine(self.pool)
        self.generator = StoryGenerator(self.engine)

    def test_single_space_raises_value_error(self):
        """Requirement 1.2: single space raises ValueError."""
        with pytest.raises(ValueError):
            self.generator.generate(" ")

    def test_multiple_spaces_raises_value_error(self):
        """Requirement 1.2: multiple spaces raise ValueError."""
        with pytest.raises(ValueError):
            self.generator.generate("     ")

    def test_tabs_raises_value_error(self):
        """Requirement 1.2: tab characters raise ValueError."""
        with pytest.raises(ValueError):
            self.generator.generate("\t\t")

    def test_newlines_raises_value_error(self):
        """Requirement 1.2: newline characters raise ValueError."""
        with pytest.raises(ValueError):
            self.generator.generate("\n\n")


class TestStoryGeneratorInvalidMode:
    """Tests for invalid mode rejection."""

    def setup_method(self):
        self.pool = ElementPool()
        self.engine = TemplateEngine(self.pool)
        self.generator = StoryGenerator(self.engine)

    def test_invalid_mode_raises_value_error(self):
        """Requirement 1.1: invalid mode raises ValueError."""
        with pytest.raises(ValueError, match="Invalid mode"):
            self.generator.generate("dragons", mode="invalid")

    def test_empty_mode_raises_value_error(self):
        """Invalid empty mode string raises ValueError."""
        with pytest.raises(ValueError, match="Invalid mode"):
            self.generator.generate("dragons", mode="")
