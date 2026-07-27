# Day 4: Functions & Error Handling

## Functions: stop repeating yourself

A function is a named, reusable block of code:

```python
def greet(name):
    return f"Hello, {name}!"

print(greet("Abebe"))   # Hello, Abebe!
print(greet("Selam"))   # Hello, Selam!
```

- `name` is a **parameter** — a placeholder the function fills in when called
- `return` sends a value back out, so you can use it elsewhere
- Without `return`, a function gives back `None` by default

```python
def add(a, b):
    return a + b

result = add(3, 5)
print(result)  # 8
```

This is exactly what an AI API call will look like later: a function that takes your input in, does work, and returns a result — you just won't have written the inside of that particular function yourself.

## Local vs. global variables, revisited

```python
def calculate_total(price, tax_rate):
    total = price * (1 + tax_rate)  # `total` only exists inside this function
    return total

print(calculate_total(100, 0.15))
print(total)  # ERROR — `total` doesn't exist out here
```

This is a *good* thing — it keeps functions self-contained and prevents one function from accidentally messing up another's variables.

## Error handling: don't let bad input crash everything

```python
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Can't divide by zero!"

print(safe_divide(10, 2))   # 5.0
print(safe_divide(10, 0))   # Can't divide by zero!
```

- Code inside `try:` runs normally
- If it fails, Python jumps to `except:` instead of crashing the whole program
- You can catch specific errors (like `ZeroDivisionError`) or a general one:

```python
try:
    age = int(input("Enter your age: "))
except ValueError:
    print("That's not a valid number.")
```

This matters a lot once you're calling external APIs (Week 3–4) — the internet can fail, a key can be wrong, a server can time out. `try/except` is what stops one bad response from crashing your whole program.

## Virtual environments (quick intro)

A virtual environment keeps each project's installed packages separate, so Project A's requirements don't conflict with Project B's. You'll use this properly in Week 3 when installing real packages — for now, just know the command exists:

```bash
python -m venv venv          # create it
source venv/bin/activate     # activate it (Mac/Linux)
venv\Scripts\activate         # activate it (Windows)
```

## Practice

Open [`practice.py`](./practice.py), complete the TODOs, then check [`solution.py`](./solution.py).

## You're done with Day 4 (and Week 1!) when you can...

- [ ] Write a function with parameters and a return value
- [ ] Explain why a variable created inside a function doesn't exist outside it
- [ ] Wrap risky code in try/except so it doesn't crash on bad input

**Next:** [Week 1 Graded Project →](../project)
