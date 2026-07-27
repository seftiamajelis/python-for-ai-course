# Week 1 Graded Project: Quiz Engine

Build a command-line quiz tool that combines everything from this week: functions, a list of dictionaries, a loop, a conditional, and error handling.

## What it should do

1. Store a small quiz as a list of dictionaries — each question has text, choices, and a correct answer.
2. Loop through the questions, show each one, and ask the user for an answer.
3. Handle bad input (e.g., typing a letter when a number is expected) without crashing.
4. Track the score and print a final result with a message based on performance.

## Requirements checklist

- [ ] At least 3 custom functions with parameters and return values
- [ ] A list of dictionaries representing the quiz data
- [ ] At least one loop iterating over the data, and one conditional making a decision based on it (e.g., scoring, pass/fail message)
- [ ] `try/except` so invalid input doesn't crash the program
- [ ] Clean, readable terminal output

## Where to start

Open [`starter.py`](./starter.py) — it has the structure laid out with `# TODO`s. Build it up piece by piece: get one question working end-to-end before adding the rest.

Stuck, or want to check your approach against a working version? See [`solution.py`](./solution.py) — but build your own first. This project is meant to be *yours*.

## Example run

```
Question 1: What does `print()` do in Python?
  1. Deletes a variable
  2. Displays output to the screen
  3. Creates a loop
Your answer (1-3): 2
Correct!

Question 2: ...
...

You scored 4/5. Nice work — you've got Week 1's fundamentals down.
```

---

**Finished?** Push this project to your own GitHub repo (you'll build on Git skills properly in Week 2) and move on to **Week 2: OOP & Data Handling**.
