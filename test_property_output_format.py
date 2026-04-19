"""Property-based tests for the output format.

Uses Hypothesis to verify that format_output produces correctly structured
output with a header, blank-line separator, and story body.
"""

from hypothesis import given, settings, strategies as st

from main import format_output


class TestOutputFormatHeaderAndSeparator:
    """Property 5: Output format includes header and separator.

    For any valid topic and successfully generated story, the formatted output
    SHALL contain a header line displaying the topic, followed by a blank line,
    followed by the story body.

    **Validates: Requirements 5.1, 5.2**
    """

    @settings(max_examples=100)
    @given(
        topic=st.text(
            alphabet=st.characters(blacklist_characters="\n\r"),
            min_size=1,
        ).filter(lambda s: s.strip()),
        story=st.text(min_size=1).filter(lambda s: s.strip()),
    )
    def test_output_format_header_and_separator(self, topic, story):
        """For any valid topic and story, the formatted output contains a
        header with the topic, a blank line, and the story body."""
        output = format_output(topic, story)

        lines = output.split("\n")

        # Header line must contain the topic
        header = lines[0]
        assert topic in header, (
            f"Header line should contain the topic '{topic}', got: {header!r}"
        )
        assert header == f"=== Story: {topic} ===", (
            f"Header should match expected format, got: {header!r}"
        )

        # Second line must be blank (separator)
        assert len(lines) >= 3, (
            f"Output should have at least 3 lines (header, blank, body), "
            f"got {len(lines)}"
        )
        assert lines[1] == "", (
            f"Second line should be blank separator, got: {lines[1]!r}"
        )

        # Remaining lines form the story body
        body = "\n".join(lines[2:])
        assert body == story, (
            f"Body should match the story, got: {body!r}"
        )
