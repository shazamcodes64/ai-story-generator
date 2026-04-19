"""Property-based tests for the TemplateEngine.

Uses Hypothesis to verify correctness properties of the template engine.
"""

from hypothesis import given, settings, strategies as st

from element_pool import ElementPool
from template_engine import TemplateEngine


class TestValidTopicProducesStoryWithTopic:
    """Property 1: Valid topic produces a story containing the topic.

    For any non-empty, non-whitespace-only string used as a topic in template
    mode, the TemplateEngine SHALL return a non-empty story string that contains
    the (stripped) topic text within it.

    **Validates: Requirements 1.1, 2.1, 2.4**
    """

    def setup_method(self):
        self.engine = TemplateEngine(ElementPool())

    @settings(max_examples=100)
    @given(topic=st.text(min_size=1).filter(lambda s: s.strip()))
    def test_valid_topic_produces_story_with_topic(self, topic):
        """For any valid topic, the generated story is non-empty and contains
        the stripped topic."""
        story = self.engine.generate(topic.strip())

        assert story, "Story should be non-empty"
        assert topic.strip() in story, (
            f"Story should contain the stripped topic '{topic.strip()}'"
        )


class TestSentenceCountBounded:
    """Property 4: Story sentence count is bounded.

    For any valid topic, the story produced by the template engine SHALL
    contain at least 3 sentences and no more than 8 sentences.

    **Validates: Requirements 2.3**
    """

    def setup_method(self):
        self.engine = TemplateEngine(ElementPool())

    @settings(max_examples=100)
    @given(
        topic=st.text(
            alphabet=st.characters(blacklist_characters="."),
            min_size=1,
        ).filter(lambda s: s.strip())
    )
    def test_sentence_count_bounded(self, topic):
        """For any valid topic (without periods), the generated story contains
        between 3 and 8 sentences."""
        story = self.engine.generate(topic.strip())

        # Count sentences by splitting on '. ' and also accounting for the
        # final sentence which ends with '.' but has no trailing space.
        # We strip the story and count occurrences of '.' as sentence
        # terminators. Since topics are guaranteed to have no periods,
        # every '.' in the output comes from the template structure.
        sentence_count = story.strip().count(".")

        assert 3 <= sentence_count <= 8, (
            f"Expected 3-8 sentences but found {sentence_count} "
            f"in story: {story!r}"
        )
