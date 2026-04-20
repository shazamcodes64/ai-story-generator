# AI Story Generator — Explained Simply

## So what is this thing?

It's a program that makes up stories for you. You give it a topic — like "a dragon who loves pizza" — and it writes a short story about it. That's it. That's the whole thing.

## How does it work?

Think of it like two different chefs in a kitchen:

### Chef 1: The Template Chef (offline mode)

This chef has a recipe book with a bunch of story templates — like Mad Libs. You know those fill-in-the-blank games?

It works like this:
- You say "I want a story about dragons"
- The program picks a random story template (like picking a random page from a book)
- It fills in the blanks with random characters, places, and events
- Out comes a story!

It's fast, works without internet, and always gives you something. But the stories are a bit basic since they follow a formula.

### Chef 2: The AI Chef (online mode)

This chef is way fancier. It sends your topic to a real AI brain on the internet (like ChatGPT or similar) and the AI writes a completely original story from scratch.

With this chef you can also pick:
- **The mood** — funny, scary, romantic, dark, epic, mysterious, sad, or just normal
- **How long** — short (a few sentences), medium (a paragraph), or long (a full page)

The AI stories are way more creative and detailed. But you need an internet connection and a free account on OpenRouter (that's the service that connects us to the AI).

### What if the AI chef calls in sick?

If the AI isn't available for any reason (no internet, the service is down, etc.), the program automatically switches to the Template Chef. So you ALWAYS get a story no matter what. Nobody goes home empty-handed.

## What does it look like when you run it?

You open your terminal (that black screen with text) and run the program. It asks you questions one at a time:

1. **What's your story about?** — You type a topic
2. **Which mode?** — Template (offline) or AI (online)
3. **What mood?** — Only if you picked AI mode
4. **How long?** — Only if you picked AI mode

Then it thinks for a second and prints your story. Done!

## What's Generative AI? (The big picture)

Generative AI is when computers create NEW stuff — stories, pictures, music, code — instead of just looking things up. It's like the difference between a librarian (finds existing books) and an author (writes new ones).

Some famous examples:
- **ChatGPT** — writes text, answers questions, has conversations
- **DALL·E / Midjourney** — creates pictures from descriptions
- **GitHub Copilot** — helps programmers write code

Our project is a mini version of this. The template mode is like a simple version of how AI works (mix and match patterns), and the AI mode uses the real deal.

## The files — what does each one do?

Think of the project like a restaurant:

| File | What it does | Restaurant analogy |
|------|-------------|-------------------|
| `main.py` | The main program you run. Shows the menu, takes your order. | The waiter |
| `story_generator.py` | Decides which chef to use and checks your order is valid. | The manager |
| `template_engine.py` | Makes stories using templates and random elements. | Chef 1 (Template Chef) |
| `element_pool.py` | Stores all the random characters, places, and events. | The pantry / ingredient shelf |
| `chatgpt_adapter.py` | Talks to the AI on the internet. | Chef 2 (AI Chef) |
| `requirements.txt` | Lists what the program needs to work. | The shopping list |
| `README.md` | The full technical documentation. | The employee handbook |
| Files starting with `test_` | Make sure everything works correctly. | Health inspectors |

## How to run it

1. Open the terminal
2. Type: `.venv/bin/python main.py`
3. Follow the prompts
4. Enjoy your story!

For AI mode, you also need to set up a free OpenRouter key first (instructions are in the README).

## TL;DR

We built a story-writing robot. You give it a topic, pick a mood and length, and it writes you a story. It can work offline with templates or online with real AI. If the AI breaks, it falls back to templates so you always get a story.
