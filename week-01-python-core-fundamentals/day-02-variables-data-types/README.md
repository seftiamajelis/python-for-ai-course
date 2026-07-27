# Day 2: Variables & Data Types

## How a Python script actually runs

Python reads your file **top to bottom, one line at a time**, and runs each line before moving to the next. There's no compiling step to think about — you write it, you run it, it executes immediately in order. Keep this in mind: if line 10 uses a variable defined on line 20, it will fail, because Python hasn't reached line 20 yet.

## Variables

A variable is just a labeled box that holds a value:

```python
age = 17
```

`age` is the label, `17` is what's inside the box. You can change what's inside later:

```python
age = 17
age = 18  # the box now holds 18 — the old value is gone
```

## Core data types

| Type | Example | Used for |
|---|---|---|
| `int` | `age = 17` | whole numbers |
| `float` | `price = 19.99` | numbers with decimals |
| `bool` | `is_student = True` | true/false values |
| `str` | `name = "Abebe"` | text |

Check any value's type with `type()`:
```python
print(type(age))     # <class 'int'>
print(type(price))   # <class 'float'>
```

## f-strings: the tool you'll use constantly

An f-string lets you drop variables directly into a sentence:

```python
name = "Abebe"
age = 17
print(f"{name} is {age} years old.")
# Output: Abebe is 17 years old.
```

You can even do quick math inside the `{}`:
```python
print(f"Next year {name} will be {age + 1}.")
```

## Comments

Anything after `#` is ignored by Python — it's a note for humans reading the code, not an instruction:

```python
# This calculates a simple discount
price = 100
discount = price * 0.1  # 10% off
```

Use comments to explain *why* something is done, not just *what* it does — the code itself already shows the "what."

## Practice

Open [`practice.py`](./practice.py), complete the TODOs, then check [`solution.py`](./solution.py).

## You're done with Day 2 when you can...

- [ ] Create variables of each core type (int, float, bool, str)
- [ ] Combine several variables into one formatted sentence with an f-string
- [ ] Explain, out loud, the difference between `int` and `float`

**Next:** [Day 3 — Loops, Conditionals & Data Structures →](../day-03-loops-conditionals-data-structures)
