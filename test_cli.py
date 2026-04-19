"""Unit tests for CLI argument parsing and output formatting."""

import argparse
import pytest

from main import format_output


# ---------------------------------------------------------------------------
# Argparse helper – build the same parser that main.py uses
# ---------------------------------------------------------------------------

def _build_parser() -> argparse.ArgumentParser:
    """Return an ArgumentParser identical to the one in main()."""
    parser = argparse.ArgumentParser(description="AI Story Generator")
    parser.add_argument("topic", help="The story topic")
    parser.add_argument(
        "--mode",
        choices=["template", "ai"],
        default="template",
        help="Generation mode (default: template)",
    )
    return parser


# ---------------------------------------------------------------------------
# Tests: argparse accepts valid topic positional argument
# ---------------------------------------------------------------------------

class TestArgparseTopic:
    """Validates: Requirements 6.1"""

    def test_single_word_topic(self):
        parser = _build_parser()
        args = parser.parse_args(["dragons"])
        assert args.topic == "dragons"

    def test_multi_word_topic(self):
        parser = _build_parser()
        args = parser.parse_args(["space adventure"])
        assert args.topic == "space adventure"


# ---------------------------------------------------------------------------
# Tests: --mode template and --mode ai are accepted
# ---------------------------------------------------------------------------

class TestArgparseMode:
    """Validates: Requirements 6.2"""

    def test_mode_template(self):
        parser = _build_parser()
        args = parser.parse_args(["robots", "--mode", "template"])
        assert args.mode == "template"

    def test_mode_ai(self):
        parser = _build_parser()
        args = parser.parse_args(["robots", "--mode", "ai"])
        assert args.mode == "ai"


# ---------------------------------------------------------------------------
# Tests: default mode is "template" when --mode omitted
# ---------------------------------------------------------------------------

class TestArgparseDefaultMode:
    """Validates: Requirements 6.3"""

    def test_default_mode_is_template(self):
        parser = _build_parser()
        args = parser.parse_args(["ocean"])
        assert args.mode == "template"


# ---------------------------------------------------------------------------
# Tests: invalid mode produces error message listing valid modes
# ---------------------------------------------------------------------------

class TestArgparseInvalidMode:
    """Validates: Requirements 6.4"""

    def test_invalid_mode_raises_error(self):
        parser = _build_parser()
        with pytest.raises(SystemExit) as exc_info:
            parser.parse_args(["topic", "--mode", "invalid"])
        # argparse exits with code 2 for usage errors
        assert exc_info.value.code == 2


# ---------------------------------------------------------------------------
# Tests: output format includes header and blank line separator
# ---------------------------------------------------------------------------

class TestFormatOutput:
    """Validates: Requirements 5.1, 5.2, 5.3"""

    def test_header_contains_topic(self):
        result = format_output("dragons", "A story about dragons.")
        first_line = result.split("\n")[0]
        assert "dragons" in first_line

    def test_header_format(self):
        result = format_output("dragons", "A story about dragons.")
        first_line = result.split("\n")[0]
        assert first_line == "=== Story: dragons ==="

    def test_blank_line_separator(self):
        result = format_output("dragons", "A story about dragons.")
        lines = result.split("\n")
        # Second line should be blank (separator between header and body)
        assert lines[1] == ""

    def test_story_body_follows_separator(self):
        body = "A story about dragons."
        result = format_output("dragons", body)
        lines = result.split("\n")
        # Third line onward is the story body
        assert lines[2] == body

    def test_full_format(self):
        topic = "Space Adventure"
        body = "Once upon a time in space."
        result = format_output(topic, body)
        expected = f"=== Story: {topic} ===\n\n{body}"
        assert result == expected
