# AI Story Generator — Technical Overview

## Project Summary

The AI Story Generator is a Python CLI application that demonstrates Generative AI concepts through two story generation approaches: deterministic template-based generation using randomized element selection, and non-deterministic AI-powered generation via large language model (LLM) inference through the OpenRouter API gateway.

## Architecture

The system follows a **Facade design pattern** with a modular architecture:

```
main.py (CLI / Interactive Menu)
    └── StoryGenerator (Facade)
            ├── TemplateEngine → ElementPool
            └── ChatGPTAdapter → OpenRouter API → LLM
```

### Design Patterns Used

- **Facade Pattern** — `StoryGenerator` provides a unified interface that hides the complexity of template selection, element randomization, and API communication behind a single `generate()` method.
- **Adapter Pattern** — `ChatGPTAdapter` wraps the OpenRouter/OpenAI API, translating our internal interface into external API calls and handling response parsing.
- **Strategy Pattern** — The `mode` parameter allows runtime selection between template-based and AI-based generation strategies without modifying client code.
- **Graceful Degradation** — When the AI service fails (network errors, timeouts, quota limits, invalid keys), the system automatically falls back to template-based generation, ensuring 100% availability.

## Module Breakdown

### `main.py` — Entry Point & Interactive CLI

- Implements an interactive menu system using Python's built-in `input()` for user prompts
- Collects user preferences: topic, generation mode, tone (8 options), and story length (3 tiers)
- Orchestrates the instantiation of all components and delegates to `StoryGenerator`
- Handles top-level exception catching and user-friendly error output

### `story_generator.py` — Core Facade

- Validates and sanitizes user input (whitespace stripping, empty input rejection)
- Routes generation requests to the appropriate engine based on the selected mode
- Implements fallback logic: if `ChatGPTAdapter.generate()` returns `None`, automatically delegates to `TemplateEngine`
- Raises `ValueError` for invalid topics or unrecognized generation modes

### `template_engine.py` — Template-Based Generation

- Maintains a collection of 3+ story templates with named placeholders (`{topic}`, `{character}`, `{setting}`, `{event}`, `{object}`)
- Uses `random.choice()` for template selection and element picking, ensuring varied output across invocations
- Employs a **sentinel-based replacement strategy** to prevent placeholder collision — the topic is temporarily replaced with a null-byte sentinel (`\x00TOPIC\x00`) before other placeholders are filled, then restored. This prevents topics like `{character}` from being incorrectly consumed during element substitution.
- Uses `str.replace()` instead of `str.format()` to safely handle curly braces in user input

### `element_pool.py` — Story Element Repository

- Stores categorized story elements in four lists: characters, settings, events, objects (minimum 5 per category)
- Provides `get_random(category)` for random element retrieval with input validation
- Raises `ValueError` for invalid category names using `getattr()` with exception handling

### `chatgpt_adapter.py` — AI Integration Layer

- Interfaces with the **OpenRouter API** (OpenAI-compatible endpoint at `https://openrouter.ai/api/v1`)
- Uses the `openai` Python SDK with a custom `base_url` to route requests through OpenRouter
- Constructs a system prompt that constrains the LLM output to the user's specified sentence count and tone
- Enforces a 30-second timeout on API requests
- Returns `None` on any failure (network errors, authentication failures, empty responses, timeouts) to trigger the fallback mechanism
- Logs descriptive warnings via Python's `logging` module for debugging

## API Integration Details

### OpenRouter

OpenRouter is an API gateway that provides access to multiple LLM providers through a single OpenAI-compatible endpoint. We use the `openrouter/auto` model identifier, which automatically routes requests to an available free model.

**Authentication**: API key via `OPENROUTER_API_KEY` environment variable

**Request format**: Standard OpenAI Chat Completions API with `messages` array containing system and user roles

**Error handling**: All exceptions are caught broadly (`except Exception`) and logged, returning `None` to trigger fallback

## Testing Strategy

The project employs two complementary testing approaches:

### Unit Tests (pytest)

- **65 total tests** across 6 test files
- Cover input validation, element pool integrity, template structure, CLI argument parsing, output formatting, and API error handling
- `ChatGPTAdapter` tests use `unittest.mock` to simulate API responses, network errors, authentication failures, and timeouts without making real API calls

### Property-Based Tests (Hypothesis)

Property-based testing uses the [Hypothesis](https://hypothesis.readthedocs.io/) library to verify **correctness properties** — formal invariants that must hold across all valid inputs. Each property runs 100 randomized iterations.

| Property | What It Verifies |
|----------|-----------------|
| **P1: Topic inclusion** | For any non-empty topic, the generated story contains that topic |
| **P2: Whitespace rejection** | Any whitespace-only string (including empty) raises `ValueError` |
| **P3: Whitespace transparency** | `generate(" topic ")` produces the same result as `generate("topic")` given the same random seed |
| **P4: Sentence count bounds** | Template output always contains 3–8 sentences |
| **P5: Output format** | Formatted output always has header line → blank line → story body |

### Why Property-Based Testing?

Traditional unit tests verify specific examples. Property-based tests verify **universal invariants** — they generate hundreds of random inputs and check that the property holds for all of them. This catches edge cases that example-based tests miss (e.g., the `{character}` topic collision bug was discovered this way).

## Key Technical Decisions

| Decision | Rationale |
|----------|-----------|
| `str.replace()` over `str.format()` | Prevents `KeyError`/`ValueError` when user topics contain curly braces |
| Sentinel-based topic replacement | Prevents placeholder collision when topic text matches a placeholder name |
| `openai` SDK with custom `base_url` | Leverages the mature OpenAI SDK while routing through OpenRouter for free model access |
| `openrouter/auto` model | Automatically selects an available free model, avoiding hardcoded model names that may be deprecated |
| Broad exception handling in adapter | Ensures any API failure triggers fallback rather than crashing the application |
| `TYPE_CHECKING` import guard | Avoids circular imports by only importing `ChatGPTAdapter` type at static analysis time |

## Generative AI Concepts Demonstrated

1. **Template-based generation** — Analogous to early NLG (Natural Language Generation) systems that use predefined structures with variable slots
2. **LLM inference** — Demonstrates prompt engineering with system prompts to constrain model output (sentence count, tone)
3. **Prompt engineering** — The system prompt is dynamically constructed based on user preferences (tone, length)
4. **Graceful degradation** — A production pattern where AI-powered features fall back to deterministic alternatives when the AI service is unavailable
5. **API gateway pattern** — Using OpenRouter as an intermediary to access multiple LLM providers through a unified interface

## Potential Questions & Answers

**Q: Why not use `str.format()` for templates?**
A: If a user enters a topic containing curly braces (e.g., `{test}`), `str.format()` would throw a `KeyError`. Using `str.replace()` treats the topic as a plain string.

**Q: What happens if the AI is down?**
A: The adapter returns `None`, and `StoryGenerator` automatically falls back to template mode. The user always gets a story.

**Q: Why property-based testing instead of just unit tests?**
A: Property-based tests generate hundreds of random inputs, catching edge cases that hand-written examples miss. For example, it found that a topic of `{character}` would be consumed by the template engine's placeholder replacement — a bug we then fixed with the sentinel approach.

**Q: What model does the AI mode use?**
A: It uses `openrouter/auto`, which is a meta-model that automatically routes to whichever free model is currently available on OpenRouter.

**Q: Can this work without any API key?**
A: Yes — template mode works fully offline with no external dependencies. AI mode is optional.

**Q: How is the tone implemented?**
A: The tone is injected into the LLM's system prompt (e.g., "The tone should be scary"). The model interprets this instruction and adjusts its output accordingly. This is a prompt engineering technique.
