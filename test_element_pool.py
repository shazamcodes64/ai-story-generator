"""Unit tests for ElementPool class."""

import pytest

from element_pool import ElementPool


class TestElementPool:
    """Tests for ElementPool initialization and get_random method."""

    def setup_method(self):
        self.pool = ElementPool()

    def test_characters_has_at_least_5_entries(self):
        assert len(self.pool.characters) >= 5

    def test_settings_has_at_least_5_entries(self):
        assert len(self.pool.settings) >= 5

    def test_events_has_at_least_5_entries(self):
        assert len(self.pool.events) >= 5

    def test_objects_has_at_least_5_entries(self):
        assert len(self.pool.objects) >= 5

    def test_get_random_characters_returns_valid_element(self):
        result = self.pool.get_random("characters")
        assert isinstance(result, str)
        assert result in self.pool.characters

    def test_get_random_settings_returns_valid_element(self):
        result = self.pool.get_random("settings")
        assert isinstance(result, str)
        assert result in self.pool.settings

    def test_get_random_events_returns_valid_element(self):
        result = self.pool.get_random("events")
        assert isinstance(result, str)
        assert result in self.pool.events

    def test_get_random_objects_returns_valid_element(self):
        result = self.pool.get_random("objects")
        assert isinstance(result, str)
        assert result in self.pool.objects

    def test_get_random_invalid_category_raises_value_error(self):
        with pytest.raises(ValueError, match="Invalid category"):
            self.pool.get_random("nonexistent")

    def test_get_random_empty_string_category_raises_value_error(self):
        with pytest.raises(ValueError, match="Invalid category"):
            self.pool.get_random("")
