"""
Phase 1 — Functions Deep Dive
==============================
Fill in each section from memory. If you have to look something up,
make a note — that's your study target.
"""

# ── 1. *args and **kwargs ──────────────────────────────────────────────────────

def demo_args_kwargs(*args, **kwargs):
    """
    TODO: Print args and kwargs in a readable way.
    Then call this function a few different ways to see what you get.
    """
    for arg in args:
        print(f"arg: {arg}")
    
    for i in kwargs:
        print(f"kwarg {i}: {kwargs[i]}")
        
    pass


# ── 2. Closures ───────────────────────────────────────────────────────────────

def make_multiplier(factor):
    """
    TODO: Return a function that multiplies its input by `factor`.
    The returned function should 'close over' factor.

    Example:
        double = make_multiplier(2)
        double(5)  # → 10
    """
    pass


# ── 3. Decorators ─────────────────────────────────────────────────────────────

def my_timer(func):
    """
    TODO: Write a decorator that prints how long the decorated function took to run.
    Don't use functools — write the wrapper function manually so you see the structure.

    Example:
        @my_timer
        def slow_function():
            time.sleep(1)
    """
    pass


def my_logger(func):
    """
    TODO: Write a decorator that prints "Calling <func name>" before the call
    and "Done" after. Use functools.wraps this time.
    """
    pass


# ── 4. Mutable default argument trap ─────────────────────────────────────────

def add_item_bad(item, collection=[]):
    """
    TODO: Explain in a comment why this function is dangerous.
    Then write a fixed version below called add_item_good.
    """
    collection.append(item)
    return collection


def add_item_good(item, collection=None):
    """
    TODO: Fix the mutable default argument problem.
    """
    pass


# ── Run / test ─────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    # Test your implementations here
    print("=== args/kwargs ===")
    demo_args_kwargs(1, 2, 3, name="Matt", tool="Cline")

    print("\n=== closures ===")
    # double = make_multiplier(2)
    # print(double(5))

    print("\n=== mutable default trap ===")
    print(add_item_bad("a"))
    print(add_item_bad("b"))  # What do you expect? What do you get?
