# Design Document

## Overview

The AI Story Generator is a Python CLI application that produces short stories from user-provided topics. It operates in two modes:

1. **Template mode** (default): Assembles stories by randomly selecting elements (characters, settings, events, objects) from curated pools and inserting them—along with the user's topic—into predefined narrative templates.
2. **AI mode** (optional): Sends the topic to the OpenAI ChatGPT API and returns the AI-generated story, falling back to template mode on any failure.

The system is structured as a set of focused Python modules with a CLI entry point powered by `argparse`. No external dependencies are required for template mode; the `openai` package is only needed for AI mode.

## Architecture

```mermaid
graph TD
    CLI["CLI Entry Point<br/>main.py"] --> SG["StoryGenerator"]
    SG --> TP["TemplateEngine"]
    SG --> CA["ChatGPTAdapter"]
    SG -->|fallback on failure| TP
    TP --> EP["ElementPool"]
    TP --> ST["StoryTemplates"]
    CA --> API["OpenAI API"]
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `main.py` | CLI argument parsing (`argparse`), orchestration |
| `story_generator.py` | Core facade: validates topic, delegates to engine or adapter |
| `template_engine.py` | Selects a template, fills placeholders with random elements and topic |
| `element_pool.py` | Stores and serves categorized story elements |
| `chatgpt_adapter.py` | Manages OpenAI API calls, timeout, error handling, fallback |

### Data Flow

1. User invokes CLI with a topic and optional `--mode` flag.
2. `main.py` parses args, instantiates `StoryGenerator`.
3. `StoryGenerator.generate(topic, mode)` validates the topic (strip + empty check).
4. If mode is `"template"`: `TemplateEngine.generate(topic)` selects a random template, picks random elements, fills placeholders, returns story string.
5. If mode is `"ai"`: `ChatGPTAdapter.generate(topic)` calls the API. On failure/timeout, falls back to step 4.
6. Story is printed to console with a header.

## Components and Interfaces

### StoryGenerator

```python
class StoryGenerator:
    def __init__(self, template_engine: TemplateEngine, chatgpt_adapter: ChatGPTAdapter | None = None):
        ...

    def generate(self, topic: str, mode: str = "template") -> str:
        """
        Validate topic, delegate to the appropriate engine.
        Returns the generated story string.
        Raises ValueError for invalid topic or mode.
        """
        ...

    def _validate_topic(self, topic: str) -> str:
        """Strip whitespace; raise ValueError if empty."""
        ...
```

### TemplateEngine

```python
class TemplateEngine:
    def __init__(self, element_pool: ElementPool, templates: list[str] | None = None):
        ...

    def generate(self, topic: str) -> str:
        """
        Select a random template, fill placeholders with random elements and topic.
        Returns a story string of 3-8 sentences.
        """
        ...
```

### ElementPool

```python
class ElementPool:
    def __init__(self):
        self.characters: list[str]  # >= 5 entries
        self.settings: list[str]    # >= 5 entries
        self.events: list[str]      # >= 5 entries
        self.objects: list[str]     # >= 5 entries

    def get_random(self, category: str) -> str:
        """Return a random element from the specified category."""
        ...
```

### ChatGPTAdapter

```python
class ChatGPTAdapter:
    TIMEOUT = 30  # seconds

    def __init__(self, api_key: str | None = None):
        """Read API key from param or OPENAI_API_KEY env var."""
        ...

    def generate(self, topic: str) -> str | None:
        """
        Call OpenAI API with system prompt constraining output to 3-6 sentences.
        Returns story string on success, None on failure (triggers fallback).
        """
        ...
```

### CLI (main.py)

```python
def main():
    parser = argparse.ArgumentParser(description="AI Story Generator")
    parser.add_argument("topic", help="The story topic")
    parser.add_argument("--mode", choices=["template", "ai"], default="template",
                        help="Generation mode (default: template)")
    args = parser.parse_args()
    # orchestrate generation and output
```

## Data Models

### ElementPool Data

The element pool is a simple in-memory dictionary of lists. No database or file I/O is needed.

```python
DEFAULT_ELEMENTS = {
    "characters": ["a brave knight", "a curious scientist", "a lost traveler", "a wise owl", "a young wizard"],
    "settings": ["in a dark forest", "on a distant planet", "in an ancient castle", "by the ocean shore", "in a bustling city"],
    "events": ["discovered a hidden treasure", "faced a great challenge", "made an unexpected friend", "solved a mysterious puzzle", "embarked on a journey"],
    "objects": ["a glowing amulet", "an old map", "a magical book", "a strange device", "a golden key"],
}
```

### Story Template Structure

Each template is a multi-sentence string with named placeholders:

```python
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
```

### Output Format

```
=== Story: <Topic> ===

<Story body text>
```


## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system — essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

### Property 1: Valid topic produces a story containing the topic

*For any* non-empty, non-whitespace-only string used as a topic in template mode, the Story_Generator SHALL return a non-empty story string that contains the (stripped) topic text within it.

**Validates: Requirements 1.1, 2.1, 2.4**

### Property 2: Whitespace-only topics are rejected

*For any* string composed entirely of whitespace characters (including the empty string), the Story_Generator SHALL raise a ValueError and not produce a story.

**Validates: Requirements 1.2**

### Property 3: Leading/trailing whitespace stripping is transparent

*For any* valid (non-whitespace-only) topic string padded with arbitrary leading and trailing whitespace, the Story_Generator SHALL produce the same story as if the topic were provided already stripped (given the same random seed).

**Validates: Requirements 1.3**

### Property 4: Story sentence count is bounded

*For any* valid topic, the story produced by the template engine SHALL contain at least 3 sentences and no more than 8 sentences.

**Validates: Requirements 2.3**

### Property 5: Output format includes header and separator

*For any* valid topic and successfully generated story, the formatted output SHALL contain a header line displaying the topic, followed by a blank line, followed by the story body.

**Validates: Requirements 5.1, 5.2**

## Error Handling

| Scenario | Handler | Behavior |
|---|---|---|
| Empty / whitespace-only topic | `StoryGenerator._validate_topic` | Raise `ValueError` with descriptive message |
| Invalid generation mode | `argparse` choices / `StoryGenerator.generate` | Print error listing valid modes ("template", "ai") |
| ChatGPT API network error | `ChatGPTAdapter.generate` | Log warning, return `None` → fallback to template |
| Invalid API key | `ChatGPTAdapter.generate` | Log warning, return `None` → fallback to template |
| Empty/invalid API response | `ChatGPTAdapter.generate` | Log warning, return `None` → fallback to template |
| API timeout (>30s) | `ChatGPTAdapter.generate` | Catch timeout exception, log warning, return `None` → fallback |
| Missing `OPENAI_API_KEY` env var | `ChatGPTAdapter.__init__` | Raise `ValueError` if AI mode requested without key |

All ChatGPT failures follow the same pattern: log a descriptive warning and fall back to template-based generation so the user always gets a story.

## Testing Strategy

### Unit Tests (pytest)

Focus on specific examples, edge cases, and integration points:

- **Topic validation**: empty string, whitespace strings, valid strings, strings with leading/trailing whitespace
- **ElementPool**: verify minimum 5 entries per category, `get_random` returns valid elements
- **Template structure**: verify >= 3 templates, each contains required placeholders (`{topic}`, `{character}`, `{setting}`, `{event}`)
- **ChatGPT adapter**: mock API success, network error, invalid key, empty response, timeout — verify fallback behavior in each case
- **CLI**: test argparse with valid/invalid arguments, default mode, mode flag
- **Output formatting**: verify header, blank line separator, error message printing
- **Randomness**: generate multiple stories with same topic, verify not all identical

### Property-Based Tests (Hypothesis)

The project will use the [Hypothesis](https://hypothesis.readthedocs.io/) library for property-based testing. Each property test maps to a correctness property above and runs a minimum of 100 iterations.

| Test | Property | Tag |
|---|---|---|
| `test_valid_topic_produces_story_with_topic` | Property 1 | Feature: ai-story-generator, Property 1: Valid topic produces a story containing the topic |
| `test_whitespace_only_topics_rejected` | Property 2 | Feature: ai-story-generator, Property 2: Whitespace-only topics are rejected |
| `test_whitespace_stripping_transparent` | Property 3 | Feature: ai-story-generator, Property 3: Leading/trailing whitespace stripping is transparent |
| `test_sentence_count_bounded` | Property 4 | Feature: ai-story-generator, Property 4: Story sentence count is bounded |
| `test_output_format_header_and_separator` | Property 5 | Feature: ai-story-generator, Property 5: Output format includes header and separator |

### Test Configuration

```python
from hypothesis import given, settings, strategies as st

@settings(max_examples=100)
@given(topic=st.text(min_size=1).filter(lambda s: s.strip()))
def test_valid_topic_produces_story_with_topic(topic):
    ...
```

### What Is NOT Property-Tested

- ChatGPT API integration (external service — use mocked example tests)
- README documentation content (static checks — use smoke tests)
- CLI argument parsing (handled by argparse — use example tests)
- Randomness/variety of output (statistical — use example tests with multiple runs)
