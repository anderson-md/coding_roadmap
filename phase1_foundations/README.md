# Phase 1 — Foundations

**Goal:** Solidify Python fundamentals before moving into automation and agentic AI work.

## Knowledge Check

Before reading anything, open `examples/` and try to write working code for each item below from memory.
The ones that feel fuzzy are your study targets.

### Functions
- [ ] Write a function using `*args` and `**kwargs` — when would you actually use each?
- [ ] Write a closure (a function that returns a function, capturing a variable)
- [ ] Write a decorator from scratch (without using `functools`) — understand what `@` is really doing
- [ ] Demonstrate the mutable default argument trap: `def f(x=[])` — why is this dangerous?

### Classes
- [ ] Write a class with `__init__`, `__repr__`, and `__eq__` implemented
- [ ] Add a `@classmethod` and a `@staticmethod` — explain when each is appropriate
- [ ] Write a subclass using `super()` correctly
- [ ] Use `@property` to make a computed attribute (e.g. `full_name` from `first` + `last`)

### Modules & Packages
- [ ] Create a package with an `__init__.py` that exposes a clean public API
- [ ] Demonstrate the difference between `import module` and `from module import thing`
- [ ] Trigger and then fix a circular import — understand why it happens

## Exercises

Work through these in `examples/`:

1. **`functions_deep_dive.py`** — closures, decorators, args/kwargs
2. **`classes_deep_dive.py`** — dunder methods, class/static methods, properties, inheritance
3. **`modules_package/`** — build a small multi-file package with a clean `__init__.py`
4. **`cli_tool.py`** — a small CLI tool for a personal task (file organizer, word counter, etc.)

## References (use after self-testing)

- [Real Python — Decorators](https://realpython.com/primer-on-python-decorators/)
- [Real Python — OOP](https://realpython.com/python3-object-oriented-programming/)
- [Real Python — Packages](https://realpython.com/python-modules-packages/)
- [Python Docs — Modules](https://docs.python.org/3/tutorial/modules.html)
