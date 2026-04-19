"""Unit tests for the ChatGPTAdapter class.

Tests cover:
- Successful API call returns story (Req 4.1, 4.2)
- Network error returns None (Req 4.3)
- Invalid API key error returns None (Req 4.3)
- Empty/invalid response returns None (Req 4.4)
- Timeout returns None (Req 4.7 / design: 30s timeout)
- Missing API key raises ValueError (Req 4.5, 4.6)
"""

from __future__ import annotations

from unittest.mock import MagicMock, patch

import pytest

from chatgpt_adapter import ChatGPTAdapter


# ---------------------------------------------------------------------------
# Helper: build a mock OpenAI client that returns a given story
# ---------------------------------------------------------------------------

def _make_mock_client(content: str | None = "A short story."):
    """Return a mock OpenAI client whose chat.completions.create returns *content*."""
    mock_client = MagicMock()
    mock_message = MagicMock()
    mock_message.content = content
    mock_choice = MagicMock()
    mock_choice.message = mock_message
    mock_response = MagicMock()
    mock_response.choices = [mock_choice]
    mock_client.chat.completions.create.return_value = mock_response
    return mock_client


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------

class TestChatGPTAdapterInit:
    """Tests for ChatGPTAdapter.__init__ — API key resolution."""

    def test_missing_api_key_raises_value_error(self):
        """Req 4.5, 4.6: No key param and no env var → ValueError."""
        with patch.dict("os.environ", {}, clear=True):
            with pytest.raises(ValueError, match="API key is required"):
                ChatGPTAdapter()

    def test_api_key_from_parameter(self):
        """Req 4.5: Key provided as parameter is accepted."""
        with patch("chatgpt_adapter.OpenAI") as mock_openai:
            adapter = ChatGPTAdapter(api_key="test-key-123")
            mock_openai.assert_called_once_with(api_key="test-key-123", timeout=30)

    def test_api_key_from_env_var(self):
        """Req 4.5: Key read from OPENAI_API_KEY env var."""
        with patch.dict("os.environ", {"OPENAI_API_KEY": "env-key-456"}):
            with patch("chatgpt_adapter.OpenAI") as mock_openai:
                ChatGPTAdapter()
                mock_openai.assert_called_once_with(api_key="env-key-456", timeout=30)


class TestChatGPTAdapterGenerate:
    """Tests for ChatGPTAdapter.generate — API call and error handling."""

    def _build_adapter(self, mock_client: MagicMock) -> ChatGPTAdapter:
        """Create an adapter with a pre-built mock client."""
        with patch("chatgpt_adapter.OpenAI", return_value=mock_client):
            adapter = ChatGPTAdapter(api_key="fake-key")
        return adapter

    # -- success ----------------------------------------------------------

    def test_successful_api_call_returns_story(self):
        """Req 4.1, 4.2: Successful call returns the story string."""
        mock_client = _make_mock_client("Once upon a time there was a hero.")
        adapter = self._build_adapter(mock_client)

        result = adapter.generate("adventure")

        assert result == "Once upon a time there was a hero."
        mock_client.chat.completions.create.assert_called_once()

    def test_successful_call_strips_whitespace(self):
        """Story text is stripped of leading/trailing whitespace."""
        mock_client = _make_mock_client("  A padded story.  \n")
        adapter = self._build_adapter(mock_client)

        result = adapter.generate("padding")

        assert result == "A padded story."

    # -- network error ----------------------------------------------------

    def test_network_error_returns_none(self):
        """Req 4.3: Network error → None (triggers fallback)."""
        mock_client = _make_mock_client()
        mock_client.chat.completions.create.side_effect = ConnectionError("network down")
        adapter = self._build_adapter(mock_client)

        result = adapter.generate("topic")

        assert result is None

    # -- invalid API key --------------------------------------------------

    def test_invalid_api_key_returns_none(self):
        """Req 4.3: AuthenticationError → None (triggers fallback)."""
        from openai import AuthenticationError

        mock_client = _make_mock_client()
        err_response = MagicMock()
        err_response.status_code = 401
        err_response.json.return_value = {"error": {"message": "invalid key"}}
        mock_client.chat.completions.create.side_effect = AuthenticationError(
            message="Incorrect API key provided",
            response=err_response,
            body={"error": {"message": "invalid key"}},
        )
        adapter = self._build_adapter(mock_client)

        result = adapter.generate("topic")

        assert result is None

    # -- empty / invalid response -----------------------------------------

    def test_empty_response_returns_none(self):
        """Req 4.4: Empty string content → None."""
        mock_client = _make_mock_client("")
        adapter = self._build_adapter(mock_client)

        result = adapter.generate("topic")

        assert result is None

    def test_whitespace_only_response_returns_none(self):
        """Req 4.4: Whitespace-only content → None."""
        mock_client = _make_mock_client("   \n\t  ")
        adapter = self._build_adapter(mock_client)

        result = adapter.generate("topic")

        assert result is None

    def test_none_content_returns_none(self):
        """Req 4.4: None content → None."""
        mock_client = _make_mock_client(None)
        adapter = self._build_adapter(mock_client)

        result = adapter.generate("topic")

        assert result is None

    # -- timeout ----------------------------------------------------------

    def test_timeout_returns_none(self):
        """Req 4.7 / design: Timeout after 30s → None (triggers fallback)."""
        from openai import APITimeoutError

        mock_client = _make_mock_client()
        mock_client.chat.completions.create.side_effect = APITimeoutError(
            request=MagicMock(),
        )
        adapter = self._build_adapter(mock_client)

        result = adapter.generate("topic")

        assert result is None
