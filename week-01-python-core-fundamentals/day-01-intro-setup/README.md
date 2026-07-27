# Day 1: Intro & Setup

## Why Python for AI?

Almost every major AI system you've heard of — the models behind ChatGPT, Gemini, image generators, self-driving cars — has Python somewhere in its stack. Not because Python is the fastest language (it isn't), but because:

- It reads close to plain English, so you spend your time thinking about the *problem*, not fighting the *syntax*.
- Nearly every AI/ML library (PyTorch, TensorFlow, Gemini's SDK, OpenAI's SDK) is built Python-first.
- It's genuinely general-purpose: the same language builds web backends (FastAPI, Django), data pipelines (pandas), games (Pygame), and AI agents. Learn it once, reuse it everywhere.

## Wait — do fundamentals even matter anymore? AI can write code now.

This is the honest question, so here's the honest answer: **yes, more than before, not less.**

An AI coding assistant can generate a working function in seconds. What it can't do for you:

- Tell you *whether* that function is actually correct for your specific case
- Explain *why* it crashed when your input didn't match its assumptions
- Catch a subtle bug that runs without error but gives the wrong answer
- Make the architectural decision of *how* the pieces of a real project should fit together

That judgment only comes from understanding the fundamentals yourself. Think of an AI assistant as a very fast junior developer working for you — useful, but only if you're skilled enough to know when it's wrong.

## What you'll set up today

1. **Python 3.11+** — [python.org/downloads](https://www.python.org/downloads/)
   - Windows: check "Add Python to PATH" during install.
   - Mac: use the installer from python.org (not just whatever came with macOS).
2. **VS Code** — [code.visualstudio.com](https://code.visualstudio.com/)
   - Install the official **Python extension** (search "Python" by Microsoft in the Extensions tab).
3. **Verify it worked** — open a terminal (VS Code has one built in: `Terminal → New Terminal`) and run:
   ```bash
   python --version
   ```
   You should see something like `Python 3.11.x`. If you see `command not found`, Python isn't on your PATH yet — reinstall and make sure that box is checked.

## Your first script

Create a file called `hello.py` and write:

```python
name = "Abebe"          # a variable holding text
reason = "to build AI things"

print(f"Hi, I'm {name}, and I'm here {reason}.")
```

Run it from the terminal:
```bash
python hello.py
```

That's it — you just wrote and ran a real Python program. `print()` is how Python shows you output, and the `f"..."` is an **f-string**, a way to drop variables directly into text (you'll use this constantly).

## Practice

Open [`practice.py`](./practice.py) in this folder and complete the `# TODO`s. Then compare with [`solution.py`](./solution.py) — but only after you've genuinely tried.

## You're done with Day 1 when you can...

- [ ] Run `python --version` successfully in your terminal
- [ ] Explain, in your own words, why fundamentals still matter even with AI coding tools
- [ ] Run your own script that prints something personalized using an f-string

**Next:** [Day 2 — Variables & Data Types →](../day-02-variables-data-types)
