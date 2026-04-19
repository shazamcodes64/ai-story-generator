# Implementation Plan: AI Story Generator

## Overview

Implement a Python CLI application that generates short stories from user-provided topics using template-based randomization and optional ChatGPT API integration. The implementation proceeds module-by-module, starting with the data layer (element pool), then the template engine, story generator facade, ChatGPT adapter, CLI entry point, and finally documentation. Property-based tests (Hypothesis) and unit tests (pytest) are woven in alongside each module.

## Tasks

- [x] 1. Set up project structure and element pool
  - [x] 1.1 Create `requirements.txt` with project dependencies
    - Add `hypothesis` and `pytest` for testing
    - Add `openai` as an optional dependency for AI mode
    - _Requirements: 4.1; enables testing for all correctness properties_

  - [x] 1.2 Create `element_pool.py` with the `ElementPool` class
    - Define `DEFAULT_ELEMENTS` dictionary with at least 5 entries per category (characters, settings, events, objects)
    - Implement `ElementPool.__init__` to initialize category lists from defaults
    - Implement `get_random(category)` to return a random element from the specified category
    - Raise `ValueError` for invalid category names
    - _Requirements: 2.1, 2.2_

  - [x] 1.3 Write unit tests for `ElementPool`
    - Verify each category has >= 5 entries
    - Verify `get_random` returns a string present in the category list
    - Verify `ValueError` raised for invalid category
    - _Requirements: 2.2_

- [x] 2. Implement template engine
  - [x] 2.1 Create `template_engine.py` with the `TemplateEngine` class
    - Define `TEMPLATES` list with at least 3 distinct story templates using named placeholders (`{topic}`, `{character}`, `{setting}`, `{event}`, `{object}`)
    - Implement `TemplateEngine.__init__` accepting an `ElementPool` and optional custom templates
    - Implement `generate(topic)` that randomly selects a template, picks random elements, fills placeholders, and returns a story string of 3–8 sentences
    - Escape or handle curly braces (`{`, `}`) in user-provided topics to prevent format string errors
    - _Requirements: 2.1, 2.3, 2.4, 3.1, 3.2, 3.3_

  - [x] 2.2 Write property test: valid topic produces story containing the topic
    - **Property 1: Valid topic produces a story containing the topic**
    - Use Hypothesis `st.text(min_size=1).filter(lambda s: s.strip())` strategy
    - Assert returned story is non-empty and contains the stripped topic
    - **Validates: Requirements 1.1, 2.1, 2.4**

  - [x] 2.3 Write property test: story sentence count is bounded
    - **Property 4: Story sentence count is bounded**
    - For any valid topic, assert the template engine output contains 3–8 sentences
    - **Validates: Requirements 2.3**

  - [x] 2.4 Write unit tests for `TemplateEngine`
    - Verify at least 3 templates exist
    - Verify each template contains `{topic}`, `{character}`, `{setting}`, `{event}` placeholders
    - Verify `generate` returns a non-empty string containing the topic
    - Verify multiple calls with the same topic can produce different stories (run 10 times, check not all identical)
    - _Requirements: 2.5, 3.1, 3.2, 3.3_

- [x] 3. Implement story generator facade
  - [x] 3.1 Create `story_generator.py` with the `StoryGenerator` class
    - Implement `__init__` accepting a `TemplateEngine` and optional `ChatGPTAdapter`
    - Implement `_validate_topic(topic)` that strips whitespace and raises `ValueError` if empty
    - Implement `generate(topic, mode="template")` that validates topic, delegates to template engine or ChatGPT adapter based on mode, and raises `ValueError` for invalid mode
    - _Requirements: 1.1, 1.2, 1.3, 2.1_

  - [x] 3.2 Write property test: whitespace-only topics are rejected
    - **Property 2: Whitespace-only topics are rejected**
    - Use Hypothesis `st.text(alphabet=st.characters(whitelist_categories=('Zs',)), min_size=0)` plus empty string
    - Assert `ValueError` is raised for all whitespace-only inputs
    - **Validates: Requirements 1.2**

  - [x] 3.3 Write property test: leading/trailing whitespace stripping is transparent
    - **Property 3: Leading/trailing whitespace stripping is transparent**
    - For any valid topic padded with arbitrary whitespace, assert the output matches the output for the stripped topic (same random seed)
    - **Validates: Requirements 1.3**

  - [x] 3.4 Write unit tests for `StoryGenerator`
    - Test valid topic acceptance and delegation to template engine
    - Test empty string raises `ValueError`
    - Test whitespace-only string raises `ValueError`
    - Test invalid mode raises `ValueError`
    - _Requirements: 1.1, 1.2, 1.3_

- [x] 4. Checkpoint
  - Ensure all tests pass, ask the user if questions arise.

- [x] 5. Implement ChatGPT adapter
  - [x] 5.1 Create `chatgpt_adapter.py` with the `ChatGPTAdapter` class
    - Implement `__init__` reading API key from parameter or `OPENAI_API_KEY` env var; raise `ValueError` if missing
    - Implement `generate(topic)` that calls OpenAI API with a system prompt constraining output to 3–6 sentences
    - Enforce 30-second timeout on API requests
    - Return `None` on any failure (network error, invalid key, empty response, timeout) to trigger fallback
    - Log descriptive warnings on failures
    - _Requirements: 4.1, 4.2, 4.3, 4.4, 4.5, 4.6_

  - [x] 5.2 Write unit tests for `ChatGPTAdapter`
    - Mock successful API call and verify story returned
    - Mock network error and verify `None` returned
    - Mock invalid API key error and verify `None` returned
    - Mock empty/invalid response and verify `None` returned
    - Mock timeout and verify `None` returned
    - Test missing API key raises `ValueError`
    - _Requirements: 4.1, 4.2, 4.3, 4.4, 4.5, 4.6_

- [x] 6. Implement CLI and output formatting
  - [x] 6.1 Create `main.py` with CLI entry point
    - Set up `argparse` with `topic` as positional argument and `--mode` flag with choices `["template", "ai"]` defaulting to `"template"`
    - Instantiate `ElementPool`, `TemplateEngine`, optionally `ChatGPTAdapter`, and `StoryGenerator`
    - Call `StoryGenerator.generate(topic, mode)` and print formatted output
    - Format output as `=== Story: <Topic> ===\n\n<Story body>`
    - Print error messages to console on failure
    - _Requirements: 5.1, 5.2, 5.3, 6.1, 6.2, 6.3, 6.4_

  - [x] 6.2 Write property test: output format includes header and separator
    - **Property 5: Output format includes header and separator**
    - For any valid topic and generated story, assert the formatted output contains a header line with the topic, followed by a blank line, followed by the story body
    - **Validates: Requirements 5.1, 5.2**

  - [x] 6.3 Write unit tests for CLI
    - Test argparse accepts valid topic positional argument
    - Test `--mode template` and `--mode ai` are accepted
    - Test default mode is `"template"` when `--mode` omitted
    - Test invalid mode produces error message listing valid modes
    - Test output format includes header and blank line separator
    - _Requirements: 6.1, 6.2, 6.3, 6.4, 5.1, 5.2, 5.3_

- [x] 7. Wire StoryGenerator fallback from AI mode to template mode
  - Update `StoryGenerator.generate` so that when mode is `"ai"` and `ChatGPTAdapter.generate` returns `None`, it automatically falls back to `TemplateEngine.generate`
  - Ensure fallback is seamless — user always receives a story
  - _Requirements: 4.3, 4.4, 4.6_

- [x] 8. Checkpoint
  - Ensure all tests pass, ask the user if questions arise.

- [x] 9. Create README with Generative AI documentation
  - [x] 9.1 Create `README.md` with project documentation
    - Add a "What is Generative AI?" section with a brief explanation
    - List at least 3 examples of Generative AI systems (e.g., ChatGPT, DALL·E, Midjourney)
    - Include at least 5 real-world use cases (e.g., content writing, code generation, art creation, music composition, game design)
    - Add a section explaining how the AI Story Generator relates to Generative AI concepts
    - Include usage instructions for the CLI (both template and AI modes)
    - _Requirements: 7.1, 7.2, 7.3, 7.4_

- [x] 10. Final checkpoint
  - Ensure all tests pass, ask the user if questions arise.

## Notes

- Tasks marked with `*` are optional and can be skipped for faster MVP
- Each task references specific requirements for traceability
- Property-based tests use Hypothesis with a minimum of 100 examples per property
- Unit tests use pytest
- The `openai` package is only required for AI mode; template mode has no external dependencies
- Checkpoints ensure incremental validation throughout implementation
