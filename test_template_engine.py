"""Unit tests for TemplateEngine class.

Validates: Requirements 2.5, 3.1, 3.2, 3.3
"""

import pytest

from element_pool import ElementPool
from template_engine import TEMPLATES, TemplateEngine


class TestTemplateEngineTemplates:
    """Tests for template structure and placeholders."""

    def test_at_least_3_templates_exist(self):
        """Requirement 3.1: at least 3 distinct story templates."""
        assert len(TEMPLATES) >= 3

    @pytest.mark.parametrize("template_index", range(len(TEMPLATES)))
    def test_template_contains_topic_placeholder(self, template_index):
        """Requirement 3.3: each template contains {topic}."""
        assert "{topic}" in TEMPLATES[template_index]

    @pytest.mark.parametrize("template_index", range(len(TEMPLATES)))
    def test_template_contains_character_placeholder(self, template_index):
        """Requirement 3.3: each template contains {character}."""
        assert "{character}" in TEMPLATES[template_index]

    @pytest.mark.parametrize("template_index", range(len(TEMPLATES)))
    def test_template_contains_setting_placeholder(self, template_index):
        """Requirement 3.3: each template contains {setting}."""
        assert "{setting}" in TEMPLATES[template_index]

    @pytest.mark.parametrize("template_index", range(len(TEMPLATES)))
    def test_template_contains_event_placeholder(self, template_index):
        """Requirement 3.3: each template contains {event}."""
        assert "{event}" in TEMPLATES[template_index]


class TestTemplateEngineGenerate:
    """Tests for the generate method."""

    def setup_method(self):
        self.pool = ElementPool()
        self.engine = TemplateEngine(self.pool)

    def test_generate_returns_non_empty_string(self):
        """Requirement 2.4: story is non-empty."""
        story = self.engine.generate("dragons")
        assert isinstance(story, str)
        assert len(story) > 0

    def test_generate_story_contains_topic(self):
        """Requirement 2.4: story includes the user-provided topic."""
        topic = "Space Adventure"
        story = self.engine.generate(topic)
        assert topic in story

    def test_multiple_calls_can_produce_different_stories(self):
        """Requirement 2.5: repeated calls with the same topic produce varied output."""
        topic = "robots"
        stories = {self.engine.generate(topic) for _ in range(10)}
        assert len(stories) > 1, "10 generations with the same topic should not all be identical"
