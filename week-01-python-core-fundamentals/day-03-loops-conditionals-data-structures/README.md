# Day 3: Loops, Conditionals & Data Structures

## Conditionals: making decisions

```python
temperature = 30

if temperature > 25:
    print("It's hot.")
elif temperature > 15:
    print("It's mild.")
else:
    print("It's cold.")
```

Only one branch runs — Python checks `if`, then `elif`, then falls back to `else` if nothing matched. This is how every AI chatbot decides "what should I do with this input?" under the hood — just a lot more `if/elif` chained together (or replaced by an AI model doing the deciding, which you'll see in Week 4).

## Local vs. global variables

```python
score = 100  # global — visible everywhere in this file

def show_score():
    print(score)  # can read the global variable

show_score()
```

A variable created **inside a function** only exists inside that function — more on this on Day 4.

## Loops: repeating actions

**`for` loop** — repeat once per item:
```python
subjects = ["Math", "Physics", "Python"]
for subject in subjects:
    print(f"Studying {subject}")
```

**`while` loop** — repeat until a condition becomes false:
```python
attempts = 0
while attempts < 3:
    print(f"Attempt {attempts + 1}")
    attempts += 1
```

Be careful with `while` — if the condition never becomes false, your program runs forever (an "infinite loop").

## Data structures

| Structure | Looks like | Ordered? | Changeable? | Used for |
|---|---|---|---|---|
| `list` | `["a", "b", "c"]` | yes | yes | a sequence you might change |
| `tuple` | `("a", "b", "c")` | yes | no | a fixed sequence that shouldn't change |
| `dict` | `{"name": "Abebe", "age": 17}` | — | yes | labeled data (key → value) |

```python
student = {"name": "Selam", "grade": 92}
print(student["name"])   # Selam
print(student["grade"])  # 92
```

Combining loops + dicts is one of the most common patterns you'll ever write:
```python
students = [
    {"name": "Selam", "grade": 92},
    {"name": "Dawit", "grade": 78},
]

for s in students:
    if s["grade"] >= 90:
        print(f"{s['name']} got an A")
```

## Practice

Open [`practice.py`](./practice.py), complete the TODOs, then check [`solution.py`](./solution.py).

## You're done with Day 3 when you can...

- [ ] Write an if/elif/else chain that makes a real decision
- [ ] Write both a `for` loop and a `while` loop from scratch
- [ ] Loop over a list of dictionaries and act on one of their values

**Next:** [Day 4 — Functions & Error Handling →](../day-04-functions-error-handling)
