# AI Story Generator

A Python CLI application that generates short stories from user-provided topics. It supports two generation modes: a local template-based mode using randomized story elements, and an optional AI-powered mode that leverages the OpenAI ChatGPT API for richer narratives.

## What is Generative AI?

Generative AI refers to a category of artificial intelligence systems that can create new content — text, images, music, code, and more — based on patterns learned from large datasets. Unlike traditional AI models that classify or predict based on existing data, generative models produce original outputs that did not exist before. These systems are typically built on deep learning architectures such as large language models (LLMs) and diffusion models, and they learn to generate content by training on vast amounts of human-created examples.

### Examples of Generative AI Systems

- **ChatGPT (OpenAI)** — A large language model that generates human-like text for conversations, writing assistance, and question answering.
- **DALL·E (OpenAI)** — An image generation model that creates original images from text descriptions.
- **Midjourney** — An AI art generator that produces detailed, stylized images from natural language prompts.
- **GitHub Copilot** — An AI-powered code completion tool that suggests code snippets and entire functions based on context.
- **Google Gemini** — A multimodal AI model capable of generating text, analyzing images, and reasoning across different types of content.

### Real-World Use Cases

1. **Content Writing** — Generative AI assists writers by drafting articles, blog posts, marketing copy, and social media content, significantly speeding up the creative process.
2. **Code Generation** — AI tools like GitHub Copilot and ChatGPT help developers write, debug, and refactor code across many programming languages.
3. **Art and Image Creation** — Artists and designers use tools like DALL·E and Midjourney to generate concept art, illustrations, and visual assets from text prompts.
4. **Music Composition** — AI models can compose original music tracks, generate melodies, and even produce full arrangements in various genres and styles.
5. **Game Design** — Game developers use generative AI to create procedural content such as levels, dialogue, character backstories, and world-building elements.
6. **Education and Tutoring** — AI-powered tutors generate personalized explanations, practice problems, and study materials tailored to individual learners.

## How the AI Story Generator Relates to Generative AI

This project demonstrates core Generative AI concepts in a hands-on way:

- **Template-based generation** mirrors the fundamental idea behind generative systems: combining learned patterns (templates and element pools) with variable inputs (the user's topic) to produce novel outputs. Each story is unique because elements are randomly selected and assembled, much like how larger AI models sample from probability distributions to create new content.

- **AI mode with ChatGPT** connects directly to a real generative AI model. When enabled, the application sends the user's topic to the OpenAI API, which uses a large language model to generate a contextually rich, original story. This showcases how modern applications integrate generative AI services to enhance their capabilities.

- **Fallback behavior** illustrates a practical pattern in AI-powered applications: when the AI service is unavailable (network errors, timeouts, missing API keys), the system gracefully falls back to template-based generation so the user always receives a result.

Together, the two modes show the spectrum of generative approaches — from rule-based randomization to neural network-powered creation — and how they can complement each other in a real application.

## Usage

### Prerequisites

- Python 3.10 or later
- Install dependencies:

```bash
pip install -r requirements.txt
```

### Template Mode (default)

Generate a story using local templates and randomized story elements. No API key required.

```bash
python main.py "Space Adventure"
```

Example output:

```
=== Story: Space Adventure ===

Once upon a time, a brave knight found themselves on a distant planet. The topic of Space Adventure was on everyone's mind. A brave knight discovered a hidden treasure while searching for a glowing amulet. It was a day no one would forget.
```

### AI Mode

Generate a story using the OpenAI ChatGPT API. Requires an `OPENAI_API_KEY` environment variable.

```bash
export OPENAI_API_KEY="your-api-key-here"
python main.py "Space Adventure" --mode ai
```

If the API call fails for any reason (network error, invalid key, timeout), the generator automatically falls back to template mode so you always get a story.

### CLI Reference

```
usage: main.py [-h] [--mode {template,ai}] topic

AI Story Generator

positional arguments:
  topic                 The story topic

options:
  -h, --help            show this help message and exit
  --mode {template,ai}  Generation mode (default: template)
```

## Running Tests

```bash
pytest
```

This runs both the unit tests and property-based tests (powered by [Hypothesis](https://hypothesis.readthedocs.io/)).
