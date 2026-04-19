# AI Story Generator

A Python CLI application that generates short stories from user-provided topics. It features an interactive menu with two generation modes: a local template-based mode using randomized story elements, and an AI-powered mode via [OpenRouter](https://openrouter.ai) with customizable tone and story length.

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

- **AI mode via OpenRouter** connects to real generative AI models. When enabled, the application sends the user's topic to a large language model through OpenRouter's API, which generates a contextually rich, original story. Users can customize the tone and length of the generated story.

- **Fallback behavior** illustrates a practical pattern in AI-powered applications: when the AI service is unavailable (network errors, timeouts, missing API keys), the system gracefully falls back to template-based generation so the user always receives a result.

Together, the two modes show the spectrum of generative approaches — from rule-based randomization to neural network-powered creation — and how they can complement each other in a real application.

## Usage

### Prerequisites

- Python 3.10 or later
- Install dependencies:

```bash
pip install -r requirements.txt
```

### Interactive Mode

Simply run the app and follow the prompts:

```bash
python main.py
```

The interactive menu will guide you through:

```
=============================================
   ✨ AI Story Generator ✨
=============================================

Enter your story topic: a pirate treasure

Select generation mode:
  [1]: template (offline, no API needed)
  [2]: ai (uses AI model)
Please choose one (or "q" to quit): 2

Select the tone:
  [1]: neutral
  [2]: funny
  [3]: dark
  [4]: scary
  [5]: romantic
  [6]: epic
  [7]: mysterious
  [8]: sad
Please choose one (or "q" to quit): 2

Select story length:
  [1]: short (3-5 sentences)
  [2]: medium (6-10 sentences)
  [3]: long (11-20 sentences)
Please choose one (or "q" to quit): 2

⏳ Generating your story...

=== Story: a pirate treasure ===

<your AI-generated story appears here>
```

### AI Mode Setup

AI mode uses [OpenRouter](https://openrouter.ai), which provides access to free AI models. To set it up:

1. Create a free account at [openrouter.ai](https://openrouter.ai)
2. Get your API key from [openrouter.ai/settings/keys](https://openrouter.ai/settings/keys)
3. Set the environment variable before running:

```bash
export OPENROUTER_API_KEY="your-key-here"
python main.py
```

If the API call fails for any reason (network error, invalid key, timeout), the generator automatically falls back to template mode so you always get a story.

### Template Mode

Template mode works offline with no API key needed. It uses randomized story elements (characters, settings, events, objects) combined with predefined narrative templates to generate unique stories.

## Features

- **Interactive menu** — guided prompts for topic, mode, tone, and length
- **Two generation modes** — offline templates or AI-powered via OpenRouter
- **8 tone options** — neutral, funny, dark, scary, romantic, epic, mysterious, sad
- **3 length options** — short (3-5 sentences), medium (6-10), long (11-20)
- **Automatic fallback** — AI failures gracefully fall back to template mode
- **Typo-tolerant** — the AI understands misspelled topics

## Running Tests

```bash
pytest
```

This runs both the unit tests and property-based tests (powered by [Hypothesis](https://hypothesis.readthedocs.io/)).

## Project Structure

```
├── main.py                          # Interactive CLI entry point
├── story_generator.py               # Core facade: validates topic, delegates generation
├── template_engine.py               # Template-based story generation
├── element_pool.py                  # Categorized story elements (characters, settings, etc.)
├── chatgpt_adapter.py               # OpenRouter AI adapter with fallback
├── requirements.txt                 # Python dependencies
├── README.md                        # This file
├── test_element_pool.py             # Unit tests for ElementPool
├── test_template_engine.py          # Unit tests for TemplateEngine
├── test_story_generator.py          # Unit tests for StoryGenerator
├── test_chatgpt_adapter.py          # Unit tests for ChatGPTAdapter
├── test_cli.py                      # Unit tests for CLI
├── test_property_template_engine.py # Property-based tests for TemplateEngine
├── test_property_story_generator.py # Property-based tests for StoryGenerator
└── test_property_output_format.py   # Property-based tests for output format
```
