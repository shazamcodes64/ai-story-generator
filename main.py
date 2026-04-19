"""CLI entry point for the AI Story Generator.

Provides an interactive menu for story generation with options for
topic, mode, tone, and length.
"""

from __future__ import annotations

import sys

from element_pool import ElementPool
from template_engine import TemplateEngine
from story_generator import StoryGenerator


def format_output(topic: str, story: str) -> str:
    """Format the story with a header and separator."""
    return f"=== Story: {topic} ===\n\n{story}"


def pick(prompt: str, options: list[str]) -> str:
    """Display a numbered menu and return the user's choice."""
    print(f"\n{prompt}")
    for i, option in enumerate(options, 1):
        print(f"  [{i}]: {option}")
    while True:
        choice = input("Please choose one (or \"q\" to quit): ").strip()
        if choice.lower() == "q":
            print("Goodbye!")
            sys.exit(0)
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            selected = options[int(choice) - 1]
            print(f"  → {selected}")
            return selected
        print(f"  Invalid choice. Enter 1-{len(options)} or \"q\" to quit.")


def main() -> None:
    """Run the interactive story generator."""
    print("=" * 45)
    print("   ✨ AI Story Generator ✨")
    print("=" * 45)

    # 1. Topic
    print()
    topic = input("Enter your story topic: ").strip()
    if not topic:
        print("Error: Topic cannot be empty.")
        sys.exit(1)

    # 2. Mode
    modes = ["template (offline, no API needed)", "ai (uses AI model)"]
    mode_choice = pick("Select generation mode:", modes)
    mode = "ai" if "ai" in mode_choice else "template"

    # 3. Tone (AI mode only)
    tone = "neutral"
    sentences = 5
    if mode == "ai":
        tones = ["neutral", "funny", "dark", "scary", "romantic", "epic", "mysterious", "sad"]
        tone = pick("Select the tone:", tones)

        # 4. Length
        lengths = ["short (3-5 sentences)", "medium (6-10 sentences)", "long (11-20 sentences)"]
        length_choice = pick("Select story length:", lengths)
        if "short" in length_choice:
            sentences = 4
        elif "medium" in length_choice:
            sentences = 8
        else:
            sentences = 15

    # Generate
    print("\n⏳ Generating your story...\n")
    try:
        pool = ElementPool()
        engine = TemplateEngine(pool)

        chatgpt_adapter = None
        if mode == "ai":
            from chatgpt_adapter import ChatGPTAdapter
            chatgpt_adapter = ChatGPTAdapter()

        generator = StoryGenerator(engine, chatgpt_adapter)
        story = generator.generate(topic, mode=mode, sentences=sentences, tone=tone)
        print(format_output(topic, story))
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)

    print()


if __name__ == "__main__":
    main()
